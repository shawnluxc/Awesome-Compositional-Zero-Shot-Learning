# Contributing

[Suggest a paper, dataset or correction](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/issues/new) in English or Chinese. Include the paper title, a primary source, and which attribute–object problem or related benchmark it studies.

For a catalog change, edit `data/papers.json`. Choose one primary topic and add the first author, publication year, venue, canonical paper URL and short English and Chinese notes. Check for the title, DOI and arXiv record before adding a new entry. When a preprint is published, update its entry and keep any useful preprint link. Use the conference or journal issue year, identify workshop tracks, and label a forthcoming accepted paper explicitly. For a preprint with no confirmed venue, use `arXiv` and its first public year.

The `code` field links to a public author implementation. A project page or code announcement can go in `project`. Dataset and split releases belong in the benchmark guides. Benchmark comparisons should identify the variant, split, candidate set, metric and source table.

Regenerate the guides from the repository root with Python 3.9 or later. The script uses the standard library.

```sh
python3 scripts/build_catalog.py
python3 scripts/build_catalog.py --check
git diff --check
```

The homepages have an editable introduction and dataset section. Their topic counts and reading picks are generated between the catalog markers. A paper’s optional `short` and numeric `pick` fields control its homepage entry.
