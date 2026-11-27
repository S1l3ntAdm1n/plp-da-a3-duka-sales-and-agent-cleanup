# plp-da-a3-duka-sales-and-agent-cleanup
Repository for Week 3 Data Analytics client engagements covering exploratory sales analysis and a reusable transaction-cleaning pipeline.

## Engagement Summaries

### Engagement 1 · Duka Electronics (Half-Year Sales Review: Jan–Jun 2026)
Analysed **1,000** orders (`seed 2026`) across five branches (**Nairobi**, **Mombasa**, **Nakuru**, **Kisumu**, **Eldoret**), five products (**Laptop**, **Tablet**, **Phone**, **Headphones**, **Charger**), and three channels (**In-store**, **Online**, **Phone order**). Derived `revenue`, `month`, `weekday`, `is_weekend`, and `price_band` (`Premium` at or above `KES 28,000`; `Value` otherwise), compared branch and product rankings, evaluated weekday versus weekend orders and monthly swings, exported `102` premium online Nairobi/Mombasa orders to `outputs/premium_online_coast_capital.csv`, and built `excel/duka_branch_summary.xlsx` (`SUMIFS`, `XLOOKUP`, and branch-by-channel totals matching pandas).

### Engagement 2 · Mobile Money Agent Network (Data Audit, Cleaning & Summaries: Mar–Apr 2026)
Audited `agent_transactions.csv` (**612** raw rows) and `agents.csv` (**20** agents, `seed 44`) across data quality dimensions, then built `clean_agent_data(txns, agents)` in `cleaning_pipeline.py` returning `(clean_df, log)` with zero hard-coded row numbers. Removed **11** exact duplicate rows (**601** rows remaining), standardised `txn_type` (`Deposit` and `Withdrawal`), parsed mixed `/` and `-` dates to ISO format, flagged and median-imputed **20** missing/invalid amounts (`amount_imputed`), flagged **53** IQR outliers (`is_outlier`, including **5** `KES 250,000` entries), preserved **8** unknown `AG099` transactions via left join with `county = "Unknown"`, produced county and weekly pivot tables, saved `outputs/agent_transactions_clean.csv`, and documented a six-dimension Data Quality Report and **Kenya Data Protection Act (2019)** privacy notes.

## How to Regenerate Data and Run Notebooks

1. Install dependencies:
   ```bash
   pip install -r requirements.txt

1.Regenerate raw datasets (duka_sales.csv, agents.csv, agent_transactions.csv):
     python generate_data.py
2. Run agent_cleanup.ipynb from top to bottom (imports clean_agent_data from cleaning_pipeline.py and generates outputs/agent_transactions_clean.csv).and checks totals against excel/duka_branch_summary.xlsx).
3. Run agent_cleanup.ipynb from top to bottom (imports clean_agent_data from cleaning_pipeline.py and generates outputs/agent_transactions_clean.csv).


Duka Electronics Executive Summary
Duka Electronics generated KES 71,792,500 in total revenue across 1,000 orders from January to June 2026.

The Nairobi branch led all locations with KES 26,106,100 in revenue (36.4% share) across 376 orders.

Laptop generated the highest product revenue at KES 41,535,000, while Tablet led unit volume with 691 units sold.

April 2026 (2026-04) was the strongest month at KES 13,518,300, beating the lowest month (June 2026 (2026-06) at KES 10,903,400) by 23.98%.

Premium online orders from Nairobi and Mombasa totaled 102 orders and KES 11,163,000 in revenue.

Agent Network Row Counts (Before vs. After)
Before cleaning (agent_transactions.csv): 612 rows (600 base records plus 12 sampled duplicate rows).

After cleaning (outputs/agent_transactions_clean.csv): 601 rows (11 exact duplicate rows removed; 8 transactions with unknown agent AG099 retained with county = "Unknown").
"""


