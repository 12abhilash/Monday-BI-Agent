import streamlit as st
import pandas as pd

from monday_api import load_boards_data
from analysis import (
    clean_dataframe,
    get_basic_stats,
    search_data,
    revenue_summary,
    leadership_summary,
)

st.set_page_config(
    page_title="Monday Business Intelligence Agent",
    page_icon="📊",
    layout="wide"
)

# ----------------------------
# LOAD DATA
# ----------------------------
deals_df, workorders_df = load_boards_data()

deals_df = clean_dataframe(deals_df)
workorders_df = clean_dataframe(workorders_df)

revenue = revenue_summary(deals_df)

# ----------------------------
# SIDEBAR
# ----------------------------
st.sidebar.title("📊 Monday BI Agent")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Deals",
        "Work Orders",
        "Search",
        "Ask AI",
        "Leadership Summary"
    ]
)

# ============================
# DASHBOARD
# ============================
if page == "Dashboard":

    st.title("📊 Monday Business Intelligence Dashboard")

    st.success("Connected to Monday.com")

    col1, col2, col3 = st.columns(3)

    col1.metric("📂 Total Deals", len(deals_df))
    col2.metric("🛠 Work Orders", len(workorders_df))
    col3.metric("📋 Total Records", len(deals_df)+len(workorders_df))

    st.divider()

    if revenue:

        st.subheader("💰 Revenue Summary")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Total Revenue",
            f"{revenue['Total Revenue']:,.2f}"
        )

        c2.metric(
            "Average Revenue",
            f"{revenue['Average Revenue']:,.2f}"
        )

        c3.metric(
            "Maximum Revenue",
            f"{revenue['Maximum Revenue']:,.2f}"
        )

    st.divider()

    st.subheader("📋 Data Statistics")

    st.json(get_basic_stats(deals_df))

    st.divider()

    st.subheader("📊 Charts")

    st.write("### Deals Distribution")
    st.bar_chart(deals_df.iloc[:,0].value_counts())

    st.write("### Work Orders Distribution")
    st.bar_chart(workorders_df.iloc[:,0].value_counts())

# ============================
# DEALS
# ============================
elif page == "Deals":

    st.title("📂 Deals")

    st.dataframe(
        deals_df,
        width="stretch",
        height=600
    )

# ============================
# WORK ORDERS
# ============================
elif page == "Work Orders":

    st.title("🛠 Work Orders")

    st.dataframe(
        workorders_df,
        width="stretch",
        height=600
    )

# ============================
# SEARCH
# ============================
elif page == "Search":

    st.title("🔍 Search")

    keyword = st.text_input("Enter keyword")

    if keyword:

        st.subheader("Matching Deals")

        st.dataframe(
            search_data(deals_df, keyword),
            width="stretch"
        )

        st.subheader("Matching Work Orders")

        st.dataframe(
            search_data(workorders_df, keyword),
            width="stretch"
        )

# ============================
# AI
# ============================
elif page == "Ask AI":

    st.title("🤖 Ask Business Questions")

    question = st.text_input(
        "Ask your business question"
    )

    if st.button("Ask"):

        q = question.lower()

        if "deal" in q:
            st.dataframe(deals_df)

        elif "work" in q:
            st.dataframe(workorders_df)

        elif "total" in q:

            st.success(f"Deals : {len(deals_df)}")
            st.success(f"Work Orders : {len(workorders_df)}")

        elif "revenue" in q or "pipeline" in q:

            if revenue:
                st.json(revenue)

        elif "summary" in q or "leadership" in q:

            st.success(
                leadership_summary(
                    deals_df,
                    workorders_df
                )
            )

        elif "stats" in q:

            st.json(
                get_basic_stats(
                    deals_df
                )
            )

        else:

            st.warning(
                "Try asking about deals, work orders, revenue, pipeline, total or leadership summary."
            )

# ============================
# LEADERSHIP
# ============================
elif page == "Leadership Summary":

    st.title("📢 Leadership Summary")

    st.info(
        leadership_summary(
            deals_df,
            workorders_df
        )
    )

    if st.button("Download Deals CSV"):

        st.download_button(
            "Download",
            deals_df.to_csv(index=False),
            file_name="deals.csv",
            mime="text/csv"
        )

    if st.button("Download Work Orders CSV"):

        st.download_button(
            "Download",
            workorders_df.to_csv(index=False),
            file_name="workorders.csv",
            mime="text/csv"
        )