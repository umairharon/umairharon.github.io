# umairharon.github.io

Personal academic website of Umair Haroon: https://umairharon.github.io

## Pages
- `index.html` – home (about, news, selected publications)
- `publications.html` – all publications, rendered from `data/publications.json`
- `research.html` – research areas, projects, supervisors
- `cv.html` – CV summary (full PDF in `data/Umair_Haroon_CV.pdf`)
- `VolE/` – VolE project page

## Publications sync with Google Scholar
`scripts/update_publications.py` reads the Google Scholar profile and writes
`data/publications.json`. The GitHub workflow runs it on every push, every Monday,
and on demand (Actions → "Deploy Jekyll…" → Run workflow). New Scholar papers appear
automatically with a placeholder thumbnail.

To add a figure, links, a full author list or mark a paper as "selected", edit
`data/pub_overrides.json` (keyed by the Scholar citation id) and put the image in
`images/papers/`. Set `"duplicate_of"` to merge a preprint into its published version.
