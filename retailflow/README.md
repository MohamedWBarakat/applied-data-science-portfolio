# RetailFlow: From Baskets to a Picking Decision

The original group course project and team contributions are described below. A later independent portfolio extension was developed with help from AI coding agents. I’m continuing to review that extension while learning and applying basket analysis and layout simulation.

Current standalone project: [dw733/retail-basket-layout-analysis](https://github.com/dw733/retail-basket-layout-analysis). This folder preserves the original coursework and portfolio history.

The original Durham College Data Visualization group project is by Mohamed Barakat, Ahmed Barakat, Hasan Syed and Hoang Anh Nguyen. Mohamed led the story and contributed product-pair ranking and attachment analysis.

The portfolio extension asks what the basket pattern would mean under explicit warehouse-layout assumptions. It selects five co-ordered products using January–August invoices, then compares fixed layouts on September–November invoices.

## Explore the layout experiment

Download or clone the repository and open [layout.html](layout.html). Change aisle spacing, bay spacing and zone capacity. The same later baskets are used for both layouts. A zone with fewer than five slots blocks the simulated result.

Discovery and confirmation support/lift stay visible beside the layout assumptions. Coordinates are illustrative. Routes include only the selected products and return to staging; they omit all other products, rack obstacles and cross-aisle constraints.

**Distance changes are calculated simulations. No real picking time, labour saving or accuracy improvement has been measured.**

## Reproduce the analysis

Download Online Retail.xlsx from the [UCI Online Retail dataset](https://doi.org/10.24432/C5BW33) and place it in retailflow/data/raw/.

```bash
# From the repository root:
python -m pip install -r requirements.txt
python retailflow/code/layout.py
python retailflow/code/analysis.py
```

The second command rebuilds the original basket analysis and charts. Its source manifest now initialises from the actual workbook, so a fresh checkout no longer depends on a missing private manifest.

```bash
cd retailflow/code
python -m unittest -v
```

[Layout evidence](data/derived/layout_evidence.json) · [Dataset attribution](data/NOTICE.md) · [Original group report](Coursework-Report.txt)

![Anchor and companion product relationships](charts/03_companions.svg)

## The next useful measurement

A real pilot needs measured travel paths, item dimensions, replenishment and storage constraints. A controlled comparison should then measure pick time and errors while accounting for order mix. The layout simulator makes those missing assumptions visible instead of turning basket co-occurrence into an unsupported savings claim.

The original group contribution is preserved. The independent portfolio extension and documentation used AI assistance.
