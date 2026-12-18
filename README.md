# PennLINC Writing Style Guide

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25390512.svg)](https://doi.org/10.5281/zenodo.25390512)

House style for writing papers in the PennLINC lab. The site is built with GitHub Pages and the [Just the Docs](https://just-the-docs.com) theme.

Each page is a Markdown file in this folder (`index.md`, `general.md`, `abstract.md`, `introduction.md`, `methods.md`, `results.md`, `discussion.md`, `ai-policy.md`, `ai-review-instructions.md`). To change a page, edit its file and open a pull request. The site rebuilds a minute or two after a change is merged into `main`.

Content is licensed under [CC BY 4.0](LICENSE).

After editing any page, run `python3 scripts/build_full_guide.py` to rebuild the one-file download in `downloads/`.

## Citation and archiving

`CITATION.cff` gives the citation shown by GitHub's "Cite this repository" button. `.zenodo.json` gives the metadata Zenodo uses when it archives a GitHub release and mints a DOI. Keep the two in step (authors, title, version). `.gitattributes` leaves the `exemplars/` PDFs out of release archives, so they are not deposited in Zenodo.

## Page views

Page views are counted with [GoatCounter](https://www.goatcounter.com) (no cookies). The site code is `goatcounter_code` in `_config.yml`; the snippets are in `_includes/head_custom.html` and `_includes/footer_custom.html`.
