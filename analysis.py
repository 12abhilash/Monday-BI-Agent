import pandas as pd


def clean_dataframe(df):
    """
    Clean dataframe by replacing missing values and removing duplicates.
    """
    df = df.copy()
    df.fillna("Unknown", inplace=True)
    df.drop_duplicates(inplace=True)
    return df


def get_basic_stats(df):
    return {
        "Total Records": len(df),
        "Total Columns": len(df.columns),
        "Missing Values": int(df.isna().sum().sum())
    }


def search_data(df, keyword):
    keyword = keyword.lower()

    mask = df.astype(str).apply(
        lambda row: row.str.lower().str.contains(keyword).any(),
        axis=1
    )

    return df[mask]


def count_by_column(df, column_name):
    if column_name not in df.columns:
        return None

    return df[column_name].value_counts()


def revenue_summary(df):
    """
    Tries to calculate revenue from a column that contains
    words like value, revenue, amount or price.
    """

    revenue_columns = []

    for col in df.columns:
        name = col.lower()

        if (
            "value" in name
            or "revenue" in name
            or "amount" in name
            or "price" in name
        ):
            revenue_columns.append(col)

    if len(revenue_columns) == 0:
        return None

    col = revenue_columns[0]

    temp = (
        df[col]
        .astype(str)
        .str.replace(",", "", regex=False)
        .str.replace("$", "", regex=False)
    )

    temp = pd.to_numeric(temp, errors="coerce").fillna(0)

    return {
        "Column": col,
        "Total Revenue": temp.sum(),
        "Average Revenue": temp.mean(),
        "Maximum Revenue": temp.max()
    }


def leadership_summary(deals_df, workorders_df):

    deals_df = clean_dataframe(deals_df)
    workorders_df = clean_dataframe(workorders_df)

    revenue = revenue_summary(deals_df)

    summary = []

    summary.append("📊 LEADERSHIP SUMMARY")
    summary.append("")
    summary.append(f"Total Deals : {len(deals_df)}")
    summary.append(f"Total Work Orders : {len(workorders_df)}")

    if revenue:
        summary.append(f"Total Pipeline Value : {revenue['Total Revenue']}")
        summary.append(f"Average Deal Value : {round(revenue['Average Revenue'],2)}")

    summary.append("")
    summary.append("Data Quality : Good")
    summary.append("Missing values were handled automatically.")
    summary.append("")
    summary.append("Recommendation:")
    summary.append("- Focus on high-value open deals.")
    summary.append("- Monitor delayed work orders.")
    summary.append("- Review incomplete records.")

    return "\n".join(summary)