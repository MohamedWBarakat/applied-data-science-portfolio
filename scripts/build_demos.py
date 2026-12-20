"""Rebuild the nine static GitHub Pages demos from reviewed project revisions.

Run python scripts/build_demos.py from the portfolio checkout after updating a
revision below. Review the HTML diff and run the browser tests before committing.
Only the standalone HTML files are copied. No Python servers run on Pages.
"""
from pathlib import Path
from urllib.request import urlopen

DOCS = Path(__file__).resolve().parents[1] / "docs"
PROJECTS = {
    "digits": ("mnist-classification-evaluation", "a584f337e9849fc1ad54be421ee1fcf6fa0defbd", "draw.html"),
    "regression": ("regression-model-validation", "b6e66067d367cb9fe75a49dbfc9df8ed89dcd1da", "explore.html"),
    "iris": ("iris-classification-api", "7e7762674ec6d385d7aaae80d7dd7cd88f45d9c8", "explore.html"),
    "soccer": ("soccer-shot-tracker", "7174e79279ba0c719de4a30bc6daff990bed3a88", "web/training.html"),
    "electricity": ("ontario-electricity-demand-forecasting", "94de6e3bfd5a6b43bf9211df9f03785a829b23aa", "explore.html"),
    "handover": ("maintenance-handover-tracker", "177e89b5795880e16ab12ca97666deb76574b50f", "explore.html"),
    "retail": ("retail-basket-layout-analysis", "1821c2517324a16c93e0f31b4abd7b09ae4eb1fa", "explore.html"),
    "housing": ("ontario-housing-price-regression", "05133c0b4907e5a6dadcd88a389f750a4d8092c5", "explore.html"),
    "bikes": ("bike-sharing-demand-analysis", "451f76c3d80ff80bc409a369fc8d31822c48c1dc", "explore.html"),
}


def with_navigation(key, repo, html):
    if html.count("<main>") != 1 or "</script>" not in html:
        raise ValueError(f"Unexpected format for {repo}")
    note = {
        "retail": "Based on group coursework by Mohamed Barakat, Ahmed Barakat, Hasan Syed and Hoang Anh Nguyen. The 12-slot comparison is my extension.",
        "electricity": 'Weather data from <a href="https://open-meteo.com/">Open-Meteo</a> under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Demand data © Independent Electricity System Operator. <a href="https://www.ieso.ca/terms-of-use">Terms of use</a>.',
        "bikes": '<a href="https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset">UCI source</a> · Hourly averages calculated from the original data under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.',
    }.get(key, "")
    nav = f"""<nav aria-label="Project links" style="display:flex;justify-content:space-between;gap:12px;font-size:14px;margin-bottom:24px;font-weight:600">
<a href="index.html">← All projects</a>
<a href="https://github.com/MohamedWBarakat/{repo}">View on GitHub ↗</a>
</nav>"""
    html = html.replace("<main>", "<main>" + nav, 1)
    if note:
        html = html.replace("</main>", f"<footer>{note}</footer></main>", 1)
    return html


def build():
    pages = {}
    for key, (repo, revision, path) in PROJECTS.items():
        url = f"https://raw.githubusercontent.com/MohamedWBarakat/{repo}/{revision}/{path}"
        with urlopen(url, timeout=45) as response:
            pages[key] = with_navigation(key, repo, response.read().decode("utf-8"))
    for key, page in pages.items():
        (DOCS / f"{key}.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    build()
