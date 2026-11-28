# Sales Performance Dashboard (Power BI)

**Author:** Wendell Williams Jr.
**Tools:** Power BI Desktop (DAX, Power Query, data modeling), Python (data generation)
**Repo:** https://github.com/wmwilliamsjr/sales-dashboard-powerbi

## The Question
For a B2B electronics distributor, how is the business performing against last year and against
sales quotas — across products, regions, and reps — and where should leadership focus?

## Why It Matters
A dashboard a manager can read in 30 seconds is the most common analyst deliverable. The value
isn't the charts — it's the model behind them: a clean star schema, time-intelligence measures,
and target-vs-actual logic.

## Dashboard
![Sales Performance Dashboard](screenshots/dashboard_overview.png)

## What It Shows
1. **2025 sales reached $3.55M at a 34.5% profit margin, up 11% year-over-year** versus 2024 —
   healthy top-line growth with margin held steady.
2. **Laptops dominate the catalog**, driving the largest share of revenue by a wide margin — the
   category to protect and grow.
3. **Revenue ≠ margin**: high-revenue laptops carry lower margins (~32–37%), while smaller items
   like the USB drive and laptop stand run 60%+ — a mix worth optimizing.
4. **Quota gap by region**: West-region reps (Marcus Webb, Grace Kim) are tracking at or below
   their prorated targets, while South-region reps (Wei Chen, Ivan Petrov) are well ahead —
   flagging exactly where to coach or reallocate.
5. Clear **holiday seasonality**, with sales peaking in November.

## How I Built It
- **Model:** a star schema — one fact table (`fact_sales`, ~7,200 rows) and three dimensions
  (product, customer, salesperson) plus a dedicated, marked Date table — with four one-to-many
  relationships flowing from dimensions into the fact.
- **DAX:** ~20 measures, including base aggregates, time intelligence (`SAMEPERIODLASTYEAR`,
  `TOTALYTD`, 3-month moving average, running total), prorated quota / target-achievement logic,
  and `RANKX` contribution — full library in `dax/DAX_measures.txt`.
- **Report:** KPI cards, a YoY trend line, a geographic sales map, a category breakdown, a
  rep-vs-quota combo chart, and a product detail table — all cross-filtered by a Year slicer.
- **Data:** seeded, reproducible synthetic dataset — see `python/generate_data.py`.

## How to Open It

- **No install needed:** view the [PDF export](dashboard/SalesPerformance.pdf) in your browser.
- **Interactive:** open `dashboard/SalesPerformance.pbix` in Power BI Desktop (free from Microsoft, Windows only) and use the Year slicer to cross-filter every visual.
- **Rebuild the data:** `cd python` then `python generate_data.py` (standard library only, no packages needed) writes the 4 tables to `data/`.

## Repository Structure
```
sales-dashboard-powerbi/
├── README.md
├── python/      # data generator
├── dax/         # DAX measures library
├── dashboard/   # .pbix file + exported PDF
├── LICENSE
└── screenshots/ # dashboard images
```

## Limitations & Next Steps
- Data is synthetic (seeded for reproducibility); patterns are realistic but not real-world.
- Next: row-level security by region, or a drill-through page per salesperson.

## About Me
Certified Pharmacy Technician (CPhT) with 10+ years in pharmacy: oncology compounding, drug ordering and inventory at Florida Cancer Specialists, and earlier roles in 340B-covered hospitals and a Federally Qualified Health Center, including drug shortage forecasting at Tallahassee Memorial HealthCare. Pursuing a B.S. in Data Analytics at SNHU; Google Advanced Data Analytics certified. Open to data analyst roles in healthcare, managed care and pharmacy benefits.