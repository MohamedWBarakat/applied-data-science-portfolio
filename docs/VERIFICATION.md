# Portfolio verification

## December 18, 2026

I checked the [portfolio](https://mohamedwbarakat.github.io/applied-data-science-portfolio/) and all nine published demos. Each page loaded its results and linked back to the portfolio.

The [browser checks](../scripts/check_demos.py) exercise the static pages in Chromium at 390 and 1,280 pixels wide. They cover work-order filtering and closure, player export and import, all eight electricity quarters, drawing a sample digit, the Iris units check and the report controls. They also check for horizontal page overflow and JavaScript errors. Both viewport runs passed.

To repeat the checks from the repository root, run these commands in a virtual environment.

```bash
python -m pip install playwright
python -m playwright install chromium
python scripts/check_demos.py
```

The [build script](../scripts/build_demos.py) records the source revision for each demo. To update a demo, change its revision, run `python scripts/build_demos.py`, review the changes and repeat the browser checks. GitHub Pages serves the committed `docs` folder.

## Scope

The browser tests cover the interactive previews. The Python servers have separate tests in their project repositories. The current housing report uses historical Ontario asking prices from July 2016. The sample soccer sessions, maintenance records and warehouse walking distances are simulated. The bike-sharing Power BI project still needs a refresh, DAX check and visual review in Power BI Desktop on Windows.
