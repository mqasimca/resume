# Local review

Open `index.html` directly and compare it with `resume.pdf` and `README.md`.
The PDF uses a single-column print layout. The site loads no third-party assets.
The project links lead to public sources when clicked.

Edit `resume.json` for work history, skills, preferences and project evidence.
The file uses JSON Resume conventions with additional fields for role preferences
and project studies. Layout and the featured experiment live in `scripts/site.html`,
`scripts/build.py` and `style.css`. The featured graphic represents the 149 of 150 trial. Update it if the baseline changes.

## Rebuild and verify

Use Python 3.11 or later with Poppler's `pdftotext` and `pdfinfo`. The initial
setup downloads Playwright and Chromium. Generation and checks work offline.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m playwright install chromium --only-shell
.venv/bin/python scripts/build.py
.venv/bin/python scripts/check.py
```

Review employment dates, public employer descriptions and LinkedIn contact preference
before sharing. Automated checks flag common contact details and local paths in
generated content. They cannot verify employment or detect every sensitive claim.
Inspect the evidence links separately. The checks do not visit external sites.
