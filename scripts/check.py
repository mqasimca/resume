"""Check generated files and browser behavior without contacting external hosts."""
import json
import re
from subprocess import check_output
from urllib.parse import urlparse

from build import ROOT, data, outputs, pdf, profiles, projects, sync_playwright, work


def check(condition, message):
    if not condition:
        raise ValueError(message)


def private(text, path):
    pattern = (r'(?i)@|mailto:|tel:|file:/|/home/|/users/|localhost|127\.0\.0\.1|'
               r'(drive|docs)\.google\.com|github_pat_|ghp_|'
               r'(?<![\w])(?:\+?1[ .-]?)?\(?[2-9]\d\d\)?[ .-]\d{3}[ .-]\d{4}\b')
    check(not re.search(pattern, text.replace('"@context"', '').replace('"@type"', '')), f"Privacy review required in {path}")


def extract(blob):
    return check_output(["pdftotext", "-", "-"], input=blob).decode()


def annotations(blob):
    lines = check_output(["pdfinfo", "-url", "-"], input=blob).decode().splitlines()
    return [line.split()[-1] for line in lines[1:] if line.strip()]


files = outputs()
for path, expected in files.items():
    check((ROOT/path).read_text() == expected, f"Rebuild {path}")
    if path.endswith((".md", ".txt")):
        for ref in re.findall(r'\]\(([^)]+)\)', expected):
            if not ref.startswith("https://"):
                target = (ROOT/path).parent.joinpath(ref).resolve()
                check(target.is_relative_to(ROOT) and target.is_file(), ref)

for path in [*files, "resume.json", "scripts/site.html"]:
    private((ROOT/path).read_text(), path)
for path in ROOT.rglob("*"):
    if not path.is_file() or any(s.startswith(".") for s in path.relative_to(ROOT).parts):
        continue
    if path.suffix in (".md", ".txt", ".json", ".html", ".py", ".css"):
        check(all(s.rstrip() == s for s in path.read_text().splitlines()), f"Trailing space in {path}")

articles = {p["url"] for p in data["publications"]}
check(len(articles) == len(data["publications"]) > 0, "Missing or duplicate articles")
for url in articles:
    check(url.startswith("https://dev.to/mqasimca/"), "Unexpected DEV author")
    check(all(url in files[f] for f in ("README.md", "llms.txt")), "Missing writing link")
urls = set(profiles.values()) | articles | {data["writingUrl"]}
for p in projects:
    urls.update([p["url"], *p["evidence"].values()])
for url in urls:
    parts = urlparse(url)
    check(parts.scheme == "https" and parts.netloc in {"github.com", "www.linkedin.com", "dev.to"} and not parts.query, url)
check(len(set(p["id"] for p in projects)) == len(projects), "Duplicate study")
team_lead_employers = [w["name"] for w in work if w["position"] == "Senior Cloud Infrastructure Engineer (Team Lead)"]
check(team_lead_employers == ["Air-Tek"], "Check the team lead employer name")
for i, w in enumerate(work):
    check(bool(w.get("endDate")) == bool(i), "Check current position")
    check(w["startDate"] <= w.get("endDate", "9999"), "Check employment dates")

blob = (ROOT/"resume.pdf").read_bytes()
text = extract(blob)
private(text, "PDF text")
private(check_output(["pdfinfo", "-"], input=blob).decode(), "PDF metadata")
check(len(text.rstrip().split("\f")) == 2, "PDF must have two pages")
for phrase in [data["basics"]["name"], *[w["name"] for w in work], *[p["name"] for p in projects], "Forward Deployed Engineer"]:
    check(phrase in text, f"Missing PDF text {phrase}")
pdf_text = " ".join(text.split())
for role in work:
    for point in role["highlights"]:
        check(point in files["README.md"] and point in pdf_text, f"Missing experience for {role['name']}")
expected_links = articles | set(profiles.values()) | {p["url"] for p in projects}
check(expected_links <= set(annotations(blob)) <= urls, "Missing or unexpected PDF links")
for project in projects:
    check(set(annotations(blob)).intersection(project["evidence"].values()), "Missing PDF evidence")
study = next(p for p in projects if p["id"] == "inferwhy")
for row in study["rows"]:
    check(row[2].replace("/", " of ") in " ".join(text.split()), "PDF completion figures")


with sync_playwright() as pw:
    browser = pw.chromium.launch()
    requests, errors = [], []
    page = browser.new_page(offline=True)
    page.on("request", lambda r: requests.append(r.url))
    page.on("pageerror", lambda err: errors.append(str(err)))
    fresh = pdf(page)
    check(extract(fresh) == text and annotations(fresh) == annotations(blob), "Rebuild PDF")
    person = json.loads(page.locator('[type="application/ld+json"]').text_content())
    check(person["@type"] == "Person" and person["name"] == data["basics"]["name"], "Person markup")
    for ref in page.locator("[href]").evaluate_all("els => els.map(e=>e.getAttribute('href'))"):
        if ref.startswith("#"):
            check(page.locator(ref).count() == 1, ref)
        else:
            check(ref in urls or (ROOT/ref).is_file(), ref)
    highlights = [point for role in work for point in role["highlights"]]
    check(page.locator("#experience li, .earlier li").all_text_contents() == highlights, "Website experience")
    check(set(page.locator("#writing article a").evaluate_all("els => els.map(e=>e.href)")) == articles,
          "Missing article on portfolio")
    for width in [320, 390, 768, 900, 1440]:
        page.set_viewport_size({"width": width, "height": 850})
        page.goto((ROOT/"index.html").as_uri())
        page.locator(".panel").click()
        check(page.locator("#inferwhy").evaluate("el=>el.open"), "Study link")
        table = page.locator("#inferwhy table")
        check(table.evaluate("""el => {
            const rect = el.getBoundingClientRect()
            return rect.left >= 0 && rect.right <= innerWidth &&
                [...el.querySelectorAll('th,td')].every(cell => cell.scrollWidth <= cell.clientWidth)
        }"""), f"Clipped capacity table at {width}")
        columns = list(zip(study["columns"], *study["rows"], strict=True))
        check(table.locator("tr").all_text_contents() == ["".join(row) for row in columns], "Capacity data")
        for p in projects:
            if p["id"] == "inferwhy":
                continue
            page.locator("#" + p["id"] + " summary").click()
        check(page.locator("details[open]").count() == len(projects), "Expansion")
        for mode in ["dark", "light"]:
            page.locator("button").click()
            check(page.locator("html").get_attribute("data-theme") == mode, "Theme")
            check(page.evaluate("document.documentElement.scrollWidth <= innerWidth"), f"Overflow at {width}")
    page.emulate_media(color_scheme="dark")
    page.goto((ROOT/"index.html").as_uri() + "#nylas")
    page.reload()
    check(page.locator("#nylas").evaluate("el => el.open"), "Direct case study URL")
    check(page.locator("html").get_attribute("data-theme") == "dark", "System theme")
    page.get_by_role("button", name="Switch to light mode").press("Enter")
    check(page.locator("html").get_attribute("data-theme") == "light", "Keyboard theme switch")
    browser.close()
    check(not errors and all(r.startswith("file:") for r in requests), "Offline rendering")
print("Passed freshness, privacy patterns, local links, JSON-LD, PDF text and links, and offline browser checks at five widths.")
