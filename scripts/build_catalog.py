"""Build the bilingual CZSL catalog and check that the published Markdown is current."""
import argparse
import json
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning"
TREE = REPO + "/tree/master"
START, END = "<!-- catalog:start -->", "<!-- catalog:end -->"


def link(label, url):
    return f"[{label}]({url})"


def topic_url(key, lang):
    path = "docs" if lang == "en" else "docs/zh"
    return f"{TREE}/{path}#topic-{key}"


def check_records(data):
    keys = {item["id"] for item in data["topics"]}
    seen_titles, seen_urls = set(), set()
    for p in data["papers"]:
        title = "".join(c for c in p["title"].casefold() if c.isalnum())
        if title in seen_titles or p["url"] in seen_urls:
            raise ValueError("Duplicate paper: " + p["title"])
        seen_titles.add(title)
        seen_urls.add(p["url"])
        if p["topic"] not in keys or not isinstance(p["year"], int):
            raise ValueError("Unknown topic or year: " + p["title"])
        for field in ("title", "first_author", "venue", "en", "zh"):
            if not p[field].strip():
                raise ValueError(f"Missing {field}: {p['title']}")
        for field in ("url", "code", "project", "venue_url", "preprint"):
            if p.get(field) and urlsplit(p[field]).scheme != "https":
                raise ValueError(f"Invalid {field}: {p['title']}")
        if p["venue"] == "arXiv" and urlsplit(p["url"]).hostname != "arxiv.org":
            raise ValueError("Expected arXiv record: " + p["title"])
    if keys != {p["topic"] for p in data["papers"]}:
        raise ValueError("Empty topic")


def venue(p):
    name = f"arXiv {p['year']}" if p["venue"] == "arXiv" else p["venue"]
    name = name.replace(" " + str(p["year"]), " " + str(p["year"]))
    source = p.get("venue_url", p["url"])
    return link(name, source) if source != p.get("preprint", p["url"]) else name


def paper_table(papers, lang):
    english = lang == "en"
    rows = ["| Paper | Venue | Code |" if english else "| 论文 | 发表渠道 | 代码 |",
            "| :--- | :--- | :--- |"]
    for p in papers:
        code = "—"
        if p.get("code"):
            label = "GitHub" if urlsplit(p["code"]).hostname == "github.com" else ("Code" if english else "代码")
            code = link(label, p["code"])
        rows.append(f"| {link(p['title'], p.get('preprint', p['url']))} | {venue(p)} | {code} |")
    return rows


def navigation(data, lang):
    english = lang == "en"
    counts = Counter(p["topic"] for p in data["papers"])
    codes = Counter(p["topic"] for p in data["papers"] if p.get("code"))
    lines = ["| Topic | Papers | With code | Reading question |" if english else
             "| 研究方向 | 论文数 | 有代码 | 阅读问题 |", "| :--- | ---: | ---: | :--- |"]
    for t in data["topics"]:
        key = t["id"]
        label = link(t[lang], topic_url(key, lang))
        lines.append(f"| {label} | {counts[key]} | {codes[key]} | {t['q_' + lang]} |")
    return lines


def guide(data, lang):
    english = lang == "en"
    lines = ["# Paper catalog" if english else "# 论文目录", "",
             f"[Home]({REPO}) · [English]({TREE}/docs#topics) · [中文]({TREE}/docs/zh#topics) · [Code / 代码]({TREE}/docs/code#code)", "",
             '<a id="topics"></a>', "", *navigation(data, lang)]
    for t in data["topics"]:
        items = [p for p in data["papers"] if p["topic"] == t["id"]]
        lines.extend(["", f'<a id="topic-{t["id"]}"></a>', "", "## " + t[lang], "", t["q_" + lang], "",
                      *paper_table(items, lang), "", "<details>", "<summary>" +
                      ("Reading notes" if english else "阅读笔记") + "</summary>", ""])
        for p in items:
            date = str(p["year"])
            if p.get("online_first_year"):
                first = p["online_first_year"]
                date += f", online {first}" if english else f"，{first} 年在线发表"
            note = f"- **{p.get('short', p['title'])}** ({p['first_author']}, {date}). {p[lang]}"
            if p.get("project"):
                note += " " + link("Project" if english else "项目页", p["project"])
            lines.append(note)
        lines.extend(["", "</details>", "", link("Back to topics" if english else "返回主题", "#topics")])
    return "\n".join(lines) + "\n"


def year_index(data):
    lines = ["# Papers by year · 按年份浏览", "", f"[Home]({REPO}) · [English topics]({TREE}/docs#topics) · [中文分类]({TREE}/docs/zh#topics)", "",
             "Papers are grouped by publication year, or by preprint year when the venue is unconfirmed. Accepted upcoming papers carry their conference year.", ""]
    years = sorted({p["year"] for p in data["papers"]}, reverse=True)
    lines.append(" · ".join(link(str(y), f"#year-{y}") for y in years))
    for year in years:
        lines.extend(["", f'<a id="year-{year}"></a>', "", f"## {year}", "", *paper_table([p for p in data["papers"] if p["year"] == year], "en")])
    return "\n".join(lines) + "\n"


def code_index(data):
    lines = ["# Papers with code · 有作者实现的论文", "", f"[Home]({REPO}) · [English topics]({TREE}/docs#topics) · [中文分类]({TREE}/docs/zh#topics)", "",
             '<a id="code"></a>', "", "Each link opens a public implementation from the paper’s authors. Project announcements and dataset-only releases are listed with the relevant paper or benchmark."]
    for t in data["topics"]:
        items = [p for p in data["papers"] if p["topic"] == t["id"] and p.get("code")]
        if items:
            lines.extend(["", f"## {t['en']} · {t['zh']}", "", *paper_table(items, "en")])
    return "\n".join(lines) + "\n"


def homepage(data, lang, text):
    english = lang == "en"
    n = len(data["papers"])
    count_code = sum(bool(p.get("code")) for p in data["papers"])
    topics = len(data["topics"])
    summary = (f"**{n} papers across {topics} topics** · " + link(f"{count_code} papers with code", TREE + "/docs/code#code") + " · Updated " if english else
               f"**{n} 篇论文，{topics} 个方向** · " + link(f"{count_code} 篇有作者实现", TREE + "/docs/code#code") + " · 更新于 ") + data["updated"]
    years = sorted({p["year"] for p in data["papers"]}, reverse=True)
    year_links = " · ".join(f'<a id="{y}"></a>' + link(str(y), TREE + f"/docs/years#year-{y}") for y in years)
    picks = sorted((p for p in data["papers"] if "pick" in p), key=lambda p: p["pick"])
    rows = ["| Paper | Venue | What to look for |" if english else "| 论文 | 发表渠道 | 看点 |", "| :--- | :--- | :--- |"]
    for p in picks:
        name = "**" + link(p["short"], p.get("preprint", p["url"])) + "**"
        if p.get("code"):
            name += " · " + link("Code" if english else "代码", p["code"])
        rows.append(f"| {name} | {venue(p)} | {p[lang]} |")
    block = [START, "", summary, "", *navigation(data, lang), "",
             ("**By year**" if english else "**按年份**") + "　" + year_links,
             "", "## Recent reading picks" if english else "## 近期选读", "", *rows, "", END]
    if text.count(START) != 1 or text.count(END) != 1:
        raise ValueError("Missing catalog markers")
    before, rest = text.split(START)
    return before + "\n".join(block) + rest.split(END)[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))
    check_records(data)
    data["papers"].sort(key=lambda p: (-p["year"], p["title"].casefold()))
    targets = {"docs/years/README.md": year_index(data), "docs/code/README.md": code_index(data)}
    for lang, home, catalog in [("en", "README.md", "docs/README.md"), ("zh", "README.zh-CN.md", "docs/zh/README.md")]:
        targets[catalog] = guide(data, lang)
        targets[home] = homepage(data, lang, (ROOT / home).read_text(encoding="utf-8"))
    for filename, rendered in targets.items():
        path = ROOT / filename
        if args.check:
            if not path.is_file() or path.read_bytes() != rendered.encode():
                raise SystemExit(f"Regenerate {filename} with python3 scripts/build_catalog.py")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(rendered, encoding="utf-8")


if __name__ == "__main__":
    main()
