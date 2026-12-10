# nazmul-karim170.github.io

Personal research website of Nazmul Karim, Ph.D. Served by GitHub Pages as plain HTML/CSS (no JavaScript, no trackers).

## Layout

- `index.html`, `publications.html`, `projects.html`, `experience.html`, `patents.html`, `service.html`, `cv.html`
- `papers/<slug>.html` — one page per paper; `blog/<slug>.html` — one post per paper
- `bib/<slug>.bib` — BibTeX files; `assets/css/style.css` — the only stylesheet; `assets/img/` — images
- `cv.pdf` — add the CV PDF at the repository root (linked from `cv.html`)
- `_drafts/` — unpublished drafts (not served by GitHub Pages)
- `_tools/` — `build.py` regenerates all HTML from `_tools/content/<slug>/{meta.json,post.html}` and the data at the top of `build.py`

## Editing

Edit `_tools/build.py` (news, experience, patents, service, projects) or `_tools/content/<slug>/` (paper posts), then run

```
python3 _tools/build.py
python3 -m http.server 8000   # preview at http://localhost:8000
```

and commit the regenerated HTML. Small edits can also be made directly in the HTML files.
