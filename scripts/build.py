"""Render the public résumé from resume.json. All assets work offline."""
import calendar
from html import escape as e
import json
from pathlib import Path
from string import Template
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "resume.json").read_text())
b, prefs, work, projects = (data[k] for k in ("basics", "preferences", "work", "projects"))
name, title, intro = b["name"], b["label"], b["summary"]
city = b["location"]["city"] + ", Canada"
locations = " or ".join(prefs["locations"]).replace("Remote", "remote")
profiles = {p["network"]: p["url"] for p in b["profiles"]}
contact = profiles[prefs["contact"]]
publications = data["publications"]
dev = data["writingUrl"]
focus = f"Seeking {prefs['roles'][0]} or {prefs['roles'][2]} roles in {locations}."
sections = {"problem": "The problem", "design": "Design", "result": "Decision", "limit": "Limits"}


def date(s):
    if not s:
        return "Present"
    parts = s.split("-")
    return (calendar.month_abbr[int(parts[1])] + " " if len(parts) > 1 else "") + parts[0]


def dates(w):
    return date(w["startDate"]) + " – " + date(w.get("endDate"))


def link(label, url):
    return f'<a href="{e(url)}">{e(label)}</a>'


def evidence(p):
    return {"Source code": p["url"], **p["evidence"]}


def mdlinks(links):
    return " · ".join(f"[{k}]({v})" for k, v in links.items())


def study(p):
    out = [f'# {p["name"]} — {p["title"]}', p["description"]]
    for field, heading in sections.items():
        out.extend(["## " + heading, p[field]])
        if field == "design":
            flow = " --> ".join(f'{chr(65+i)}["{v}"]' for i, v in enumerate(p["flow"]))
            out.append(f"```mermaid\nflowchart LR\n    {flow}\n```")
            if "rows" in p:
                rows = [p["columns"], ["---"] * len(p["columns"]), *p["rows"]]
                out.append("\n".join("| " + " | ".join(row) + " |" for row in rows))
                out.append("Latency figures show the worst per-round p95.")
    return "\n\n".join(out + ["## Evidence", mdlinks(evidence(p)), "[Back to résumé](../README.md)"]) + "\n"


# Additional career detail for the GitHub README only.
README_EXPERIENCE = {
    ("Nylas", "2021-03"): [
        "Contributed to system design and capacity planning for services running on AWS and Google Cloud.",
    ],
    ("Air-Tek", "2018-11"): [
        "Used Terraform to provision RabbitMQ, IBM MQ and MongoDB alongside Consul and Vault.",
        "Automated daily maintenance with PowerShell and wrote EC2 user data scripts to configure instances at launch.",
    ],
    ("ADESA", "2017-10"): [
        "Used AWS Systems Manager to configure deployments and maintained Nexus for build artifacts.",
        "Connected application networks through VPC peering and managed Kinesis streams and Redis across AWS accounts.",
    ],
    ("Allied Technical Services", "2016-11"): [
        "Configured Weave for communication between containers and Fabio to route requests to services in the Docker cluster.",
        "Designed the release strategy and built a centralized logging system with Fluentd, Elasticsearch and Kibana.",
    ],
    ("WebCanada", "2015-06"): [
        "Managed servers in Rackspace Cloud and worked with developers to roll out website changes across development, test and production.",
        "Monitored CPU, memory, storage and network usage on VMware ESX hosts and virtual machines. Managed snapshots and configured Linux software RAID with mdadm.",
    ],
    ("WebSouls", "2011-06"): [
        "Ran DNS with BIND, managed mail delivery with Postfix and Exim, and troubleshot spam filtering for hosted email customers.",
        "Maintained Apache, Nginx and IIS web servers and tuned MySQL and SQL Server databases across Linux and Windows environments.",
    ],
}

README_TOOLS = [
    ("Languages and scripting", "Go, Rust, Bash, PowerShell, Groovy"),
    ("AI and developer tools", "LLM inference benchmarking, llama.cpp, vLLM, Model Context Protocol (MCP), REST APIs, CLI development"),
    ("Cloud and containers", "AWS, Google Cloud (GCP), Kubernetes (EKS, GKE), Docker, Nomad, LXD"),
    ("Infrastructure and configuration", "Terraform, Packer, Ansible, Puppet, Consul, HashiCorp Vault"),
    ("Networking and security", "AWS IAM, GuardDuty, CloudTrail, WAF, KMS, Transit Gateway, VPC peering"),
    ("Build and deployment", "Argo CD, Jenkins, GitLab CI/CD, AWS CodeBuild, Azure Pipelines, Nexus"),
    ("Observability", "Go performance profiling, OpenTelemetry, Prometheus, Thanos, Grafana, ClickHouse, Datadog, New Relic"),
    ("Logging and search", "Elasticsearch, Fluentd, Kibana"),
    ("Messaging and streaming", "RabbitMQ, IBM MQ, Google Cloud Pub/Sub, Amazon Kinesis"),
    ("Databases and caching", "PostgreSQL, MySQL, SQL Server, MongoDB, Redis"),
    ("Systems and virtualization", "Linux, FreeBSD, Solaris, Windows Server, VMware ESXi, KVM, Xen, Hyper-V"),
]


def markdown():
    files = {}
    readme = [f"# {name}", f"**{title} at {work[0]['name']}** · {city}", focus,
              mdlinks({"Contact on LinkedIn": contact, "GitHub": profiles["GitHub"],
                       "PDF résumé": "resume.pdf", "Structured résumé": "resume.json"}),
              intro, "## Selected engineering work"]
    agents = [f"# {name}", f"> {title} at {work[0]['name']}. {city}. {focus}", intro,
              "Employment history is self-reported. Project evidence is linked below. Benchmark results describe local experiments.",
              "## Résumé", "- [Employment, skills, preferences and evidence](resume.json)",
              "- [PDF résumé](resume.pdf)", "- " + mdlinks(profiles), "\n## Case studies"]
    for p in projects:
        path = f'case-studies/{p["id"]}.md'
        files[path] = study(p)
        readme += [f'### [{p["name"]} · {p["title"]}]({path})', p["description"], mdlinks(evidence(p))]
        agents.append(f'- [{p["name"]}]({path}) — {p["description"]} ' + mdlinks(evidence(p)))
    articles = [f'- [{p["name"]}]({p["url"]}) — {p["summary"]}' for p in publications]
    writing = ["## Technical writing", "", *articles, "", f"[More articles on DEV]({dev})"]
    agents.extend(["", *writing])
    readme.extend(["\n".join(writing), "## Experience"])
    remaining = README_EXPERIENCE.copy()
    for w in work:
        extra = remaining.pop((w["name"], w["startDate"]), [])
        readme += [f'### {w["name"]} · {w["position"]} · {dates(w)}',
                   "\n".join("- " + h for h in [*w["highlights"], *extra])]
    if remaining:
        raise ValueError(f"Unmatched README experience entries: {list(remaining)}")
    tools = ["| Area | Tools and technologies |", "| --- | --- |"]
    tools.extend(f"| {area} | {items} |" for area, items in README_TOOLS)
    readme += ["## Tools and technologies", "\n".join(tools),
               "## Certifications by year earned", "\n".join("- " + cert(c) for c in data["certificates"]),
               "[Contact on LinkedIn](" + contact + ") · [Machine-readable index](llms.txt)"]
    files["README.md"] = "\n\n".join(readme) + "\n"
    files["llms.txt"] = "\n\n".join(agents[:5]) + "\n" + "\n".join(agents[5:]) + "\n"
    return files


def cert(c):
    return f'{c["issuer"]} {c["name"]} ({c["date"]})'


def job(w):
    bullets = "".join(f"<li>{e(h)}</li>" for h in w["highlights"])
    return f"""<article><h3>{e(w['name'])} · {e(w['position'])}</h3>
    <small>{dates(w)}</small><ul>{bullets}</ul></article>"""


def details(p):
    content = ""
    for field, heading in sections.items():
        content += f"<h4>{heading}</h4><p>{e(p[field])}</p>"
        if field == "design":
            content += '<ol class="flow">' + "".join(f"<li>{e(v)}</li>" for v in p["flow"]) + "</ol>"
            if "rows" in p:
                content += '<table><caption>Capacity test · Worst p95 across rounds</caption>'
                for index, (label, *values) in enumerate(zip(p["columns"], *p["rows"], strict=True)):
                    content += f'<tr><th scope="row">{e(label)}</th>'
                    for value in values:
                        content += f'<th scope="col">{e(value)}</th>' if index == 0 else f"<td>{e(value)}</td>"
                    content += "</tr>"
                content += "</table>"
    links = "".join(link(k, v) for k, v in evidence(p).items())
    return f"""<details id="{p['id']}"><summary><span class="tag">{e(p['name'])} / {e(p['language'])}</span>
    <strong>{e(p['title'])}</strong></summary><div class="body"><p>{e(p['description'])}</p>
    {content}<div class="links">{links}</div></div></details>"""


def site():
    person = {"@context": "https://schema.org", "@type": "Person", "name": name,
              "jobTitle": title, "worksFor": {"@type": "Organization", "name": work[0]["name"]},
              "sameAs": [*profiles.values(), dev], "description": intro,
              "address": {"@type": "PostalAddress", "addressLocality": b["location"]["city"], "addressCountry": b["location"]["countryCode"]},
              "knowsAbout": [k for s in data["skills"] for k in s["keywords"]]}
    articles = "".join(
        f'<article><h3>{link(p["name"], p["url"])}</h3><p>{e(p["summary"])}</p></article>'
        for p in publications)
    print_articles = " · ".join(link(p["label"], p["url"]) for p in publications)
    skills = "".join(f'<p><b>{e(s["name"])}</b> · {e(", ".join(s["keywords"]))}</p>' for s in data["skills"])
    certs = "".join(f'<li>{e(cert(c))}</li>' for c in data["certificates"])
    study = next(p for p in projects if p["id"] == "inferwhy")
    baseline, improved = study["rows"]
    done, total = map(int, baseline[2].split("/"))
    if (done, total) != (149, 150):
        raise ValueError("Update the featured graphic to match the revised trial")
    dots = "".join(f'<circle cx="{10+i%15*21}" cy="{10+i//15*18}" r="4" fill="#71e5bf"/>' if i < done
                   else '<path d="M299 167l10 10m0-10-10 10" stroke="#ffac77" stroke-width="3"/>' for i in range(total))
    print_projects = ""
    for p in projects:
        proof, url = next(iter(p["evidence"].items()))
        summary = p["design"] if p["id"] == "nylas" else p["description"]
        print_projects += f'<article><h3>{link(p["name"],p["url"])} · {link(proof,url)}</h3><p>{e(summary)}</p></article>'
    return Template((ROOT/"scripts/site.html").read_text()).substitute(
        name=e(name), title=e(title), city=e(city), company=e(work[0]["name"]), intro=e(intro),
        focus=e(focus), person=json.dumps(person, ensure_ascii=False).replace("<", r"\u003c"),
        contact=e(contact), github=e(profiles["GitHub"]), dots=dots, done=done, total=total,
        latency=e(baseline[3]), completed=e(improved[2]),
        studies="".join(map(details, projects)), recent="".join(map(job, work[:2])),
        previous="".join(map(job, work[2:])), skills=skills, articles=articles, print_articles=print_articles, dev=e(dev), certificates=certs, print_projects=print_projects,
        print_links=" · ".join(link(url.removeprefix("https://www.").removeprefix("https://"), url) for url in profiles.values()))


def outputs():
    return {**markdown(), "index.html": site()}


def pdf(page):
    page.goto((ROOT / "index.html").as_uri())
    return page.pdf(prefer_css_page_size=True, tagged=True)


if __name__ == "__main__":
    for path, body in outputs().items():
        (ROOT / path).write_text(body)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        (ROOT / "resume.pdf").write_bytes(pdf(browser.new_page()))
        browser.close()
