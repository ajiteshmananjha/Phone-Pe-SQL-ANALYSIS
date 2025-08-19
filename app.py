import streamlit as st
import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="PhonePe Pulse Dashboard", layout="wide")
st.title("📱 PhonePe Pulse SQL + Python Dashboard")

# Connect to MySQL
@st.cache_resource
def load_data():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="AIR13712",
        database="phonepe_pulse"
    )
    dfs = {}
    queries = {
        "df1": "SELECT year, SUM(amount) AS total_amount FROM aggregated_transaction GROUP BY year",
        "df2": "SELECT state, SUM(amount) AS total FROM map_transaction GROUP BY state ORDER BY total DESC LIMIT 10",
        "df3": """
            SELECT CONCAT(year, "-Q", quarter) AS period, SUM(amount) AS total_amount
            FROM aggregated_transaction
            GROUP BY year, quarter
            ORDER BY year, quarter
        """,
        "df4": "SELECT state, SUM(registered_users) AS total_users FROM map_user GROUP BY state ORDER BY total_users DESC LIMIT 10",
        "df5": """
            SELECT brand, SUM(count) AS user_count
            FROM device_usage
            GROUP BY brand
            ORDER BY user_count DESC
            LIMIT 10
        """,
        "df_devices": """
            SELECT year, quarter, brand, SUM(count) AS registered_users
            FROM device_usage
            GROUP BY year, quarter, brand
        """,
        "df_txn": """
            SELECT year, quarter, state, SUM(count) AS total_txn, SUM(amount) AS total_amount
            FROM aggregated_transaction
            GROUP BY year, quarter, state
        """,
        "df_ins": """
            SELECT year, quarter, state, SUM(count) AS policy_count, SUM(amount) AS total_insurance
            FROM aggregated_insurance
            GROUP BY year, quarter, state
        """,
        "df_expand": """
            SELECT state, year, quarter, SUM(count) AS txn_count, SUM(amount) AS txn_amount
            FROM aggregated_transaction
            GROUP BY state, year, quarter
        """,
        "df_engage": """
            SELECT state, year, quarter, SUM(registered_users) AS users, SUM(app_opens) AS opens
            FROM map_user
            GROUP BY state, year, quarter
        """
    }

    for key, q in queries.items():
        dfs[key] = pd.read_sql(q, conn)
    conn.close()
    return dfs

dfs = load_data()

# Tabs
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "📊 Transaction Overview", "🌐 Top States", "📱 Device Usage",
    "🛡️ Insurance Trends", "📈 Market Expansion", "👥 User Engagement"
])

with tab1:
    st.subheader("Total Transaction Amount per Year")
    st.bar_chart(dfs["df1"].set_index("year"))

    st.subheader("Quarter-wise Transaction Trends")
    st.line_chart(dfs["df3"].set_index("period"))

with tab2:
    st.subheader("Top 10 States by Transaction Amount")
    fig, ax = plt.subplots()
    sns.barplot(data=dfs["df2"], x="total", y="state", ax=ax)
    st.pyplot(fig)

    st.subheader("Top 10 States by Registered Users")
    fig2, ax2 = plt.subplots()
    sns.barplot(data=dfs["df4"], x="total_users", y="state", ax=ax2)
    st.pyplot(fig2)

with tab3:
    st.subheader("Top 10 Device Brands by User Count")
    st.bar_chart(dfs["df5"].set_index("brand"))

with tab4:
    st.subheader("Insurance Policy Count and Premium by State")
    fig4, ax4 = plt.subplots(figsize=(10, 6))
    sns.barplot(data=dfs["df_ins"].groupby("state").sum(numeric_only=True).reset_index().sort_values("total_insurance", ascending=False).head(10),
                x="total_insurance", y="state", ax=ax4)
    st.pyplot(fig4)

with tab5:
    st.subheader("Transaction Trends for Expansion Strategy")
    st.dataframe(dfs["df_expand"].sort_values("txn_amount", ascending=False).head(20))

with tab6:
    st.subheader("User Engagement (Registered Users vs App Opens)")
    fig6, ax6 = plt.subplots(figsize=(10, 6))
    sns.scatterplot(data=dfs["df_engage"], x="users", y="opens", hue="state", ax=ax6)

    # Move legend outside
    ax6.legend(bbox_to_anchor=(1.05, 1), loc='upper left', borderaxespad=0.)

    st.pyplot(fig6)

