import numpy as np
import pandas as pd


def clean_agent_data(txns: pd.DataFrame, agents: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Clean, validate, flag, and merge mobile money agent transaction records.

    Parameters
    ----------
    txns : pd.DataFrame
        Raw transaction records from ``agent_transactions.csv``.
    agents : pd.DataFrame
        Registered agent metadata from ``agents.csv`` with ``agent_id``,
        ``county``, and ``onboarded``.

    Returns
    -------
    tuple[pd.DataFrame, dict]
        A tuple ``(clean_df, log)`` containing the cleaned DataFrame and a
        dictionary logging row counts, cleaning actions, and thresholds.
    """
    df = txns.copy()
    log: dict[str, object] = {
        "raw_txn_rows": int(len(df)),
        "raw_agent_rows": int(len(agents)),
    }

    # Task 2: Remove exact duplicate transactions
    before_dedup = len(df)
    df = df.drop_duplicates().copy()
    duplicates_removed = before_dedup - len(df)
    log["duplicates_removed"] = int(duplicates_removed)
    log["rows_after_dedup"] = int(len(df))

    # Task 3: Standardise txn_type into "Deposit" and "Withdrawal"
    type_series = df["txn_type"].astype("string").str.strip().str.lower()
    type_map = {"deposit": "Deposit", "withdrawal": "Withdrawal"}
    invalid_type_mask = type_series.isna() | (~type_series.isin(type_map))
    log["non_standard_txn_type_rows"] = int(invalid_type_mask.sum())
    df["txn_type"] = type_series.map(type_map)

    # Task 4a: Parse txn_date to datetime (handling "/" and "-")
    date_str = df["txn_date"].astype("string").str.strip()
    log["slash_date_rows"] = int(date_str.str.contains("/", na=False).sum())
    parsed_dates = pd.to_datetime(
        date_str.str.replace("/", "-", regex=False),
        format="%Y-%m-%d",
        errors="coerce",
    )
    log["unparsed_txn_dates"] = int(parsed_dates.isna().sum())
    df["txn_date"] = parsed_dates

    # Task 4b & Task 5: Convert amount to numeric, flag missing/invalid, and impute
    amount_num = pd.to_numeric(df["amount"], errors="coerce")
    missing_mask = amount_num.isna()
    df["amount_imputed"] = missing_mask
    log["missing_amount_rows_imputed"] = int(missing_mask.sum())

    # Impute with median per txn_type (skewed lognormal amounts; median resists extremes)
    medians_by_type = amount_num.groupby(df["txn_type"]).transform("median")
    overall_median = amount_num.median()
    df["amount"] = amount_num.fillna(medians_by_type).fillna(overall_median).astype(float)
    log["imputation_method"] = "median_by_txn_type_with_overall_median_fallback"

    # Task 6: Flag outliers using the 1.5 * IQR rule on amount
    q1 = float(df["amount"].quantile(0.25))
    q3 = float(df["amount"].quantile(0.75))
    iqr = q3 - q1
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr
    df["is_outlier"] = (df["amount"] < lower_bound) | (df["amount"] > upper_bound)

    log["iqr_q1"] = q1
    log["iqr_q3"] = q3
    log["iqr_value"] = float(iqr)
    log["iqr_lower_bound"] = float(lower_bound)
    log["iqr_upper_bound"] = float(upper_bound)
    log["outliers_flagged"] = int(df["is_outlier"].sum())
    log["kes_250000_count"] = int((df["amount"] == 250000).sum())

    # Task 7: Merge with agents register and handle unknown agent IDs
    agents_unique = agents.drop_duplicates(subset=["agent_id"]).copy()
    merged = df.merge(agents_unique, on="agent_id", how="left")
    unknown_mask = merged["county"].isna()
    log["unknown_agent_txns"] = int(unknown_mask.sum())
    log["unknown_agent_ids"] = sorted(
        merged.loc[unknown_mask, "agent_id"].dropna().unique().tolist()
    )
    merged["county"] = merged["county"].fillna("Unknown")
    log["final_rows"] = int(len(merged))

    return merged, log
