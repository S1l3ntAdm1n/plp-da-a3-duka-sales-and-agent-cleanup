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
