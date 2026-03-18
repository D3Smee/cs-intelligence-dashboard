import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import anthropic
import os
from dotenv import load_dotenv

load_dotenv()


# --- Page Config ---
st.set_page_config(page_title= "CS Intelligence Dashboard", layout="wide")
st.title("🧠 CS Intelligence Dashboard")
st. caption("Account health, churn risk, and portfolio visibility - built for CS Leaders.")

# get data 
#@st.cache_resource
#def get_client():
 #   return anthropic.Anthropic()

#client = get_client()

#---Load Data ---
@st.cache_data
def load_data():
    df = pd.read_csv("customers.csv")
    return df

df = load_data()

#---sidebar filters ---
st.sidebar.header("Filters")
selected_tier = st.sidebar.multiselect("Tier", options=df["tier"].unique(), default=df["tier"].unique())
selected_risk = st.sidebar.multiselect("Churn Risk", options = ["High", "Medium", "Low"], default=["High", "Medium", "Low"])
selected_csm  = st.sidebar.multiselect("CSM Owner", options=df["csm_owner"].unique(), default=df["csm_owner"].unique())

filtered_df = df[
    df["tier"].isin(selected_tier) &
    df["churn_risk"].isin(selected_risk) &
    df["csm_owner"].isin(selected_csm)
]

if filtered_df.empty:
    st.warning("No accounts match your filters.")
    st.stop()
    
#---KPI Row---
st.subheader("Portfolio Overview")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Accounts", len(filtered_df))
col2.metric("Total ARR", f"${filtered_df['arr'].sum():,.0f}")
col3.metric("Avg Health Score", f"{filtered_df['health_score'].mean():.1f}")
col4.metric("High Risk Accounts", len(filtered_df[filtered_df["churn_risk"] == "High"]))

st.divider()

#---Charts Row ---
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("Churn Risk Breakdown")
    risk_counts = filtered_df["churn_risk"].value_counts().reindex(["High", "Medium", "Low"])
    colors = ["#ef4444", "#f97316", "#22c55e"]
    fig, ax = plt.subplots()
    ax.bar(risk_counts.index, risk_counts.values, color=colors)
    ax.set_ylabel("Number of Accounts")
    st.pyplot(fig)

with col_right:
    st.subheader("Health Score Distribution")
    fig2, ax2 = plt.subplots()
    ax2.hist(filtered_df["health_score"], bins=10, color="#6366f1", edgecolor="white")
    ax2.set_xlabel("Health Score")
    ax2.set_ylabel("Count")
    st.pyplot(fig2)

st.divider()

# --- AI Account Summary ---
st.subheader("🤖 AI Account Summary")
account_names = filtered_df["company_name"].tolist()
selected_account = st.selectbox("Select an account to analyze:", account_names)

if selected_account:
    row = filtered_df[filtered_df["company_name"] == selected_account].iloc[0]
    
    prompt = f"""
You are a Customer Success Manager reviewing an account. Based on the data below, write a concise 3-4 sentence account summary that includes:
1. Overall health assessment
2. The biggest risk factor
3. A recommended next action

Account Data:
- Company: {row['company_name']}
- Tier: {row['tier']}
- ARR: ${row['arr']:,.0f}
- Health Score: {row['health_score']} / 100
- Churn Risk: {row['churn_risk']}
- Days Since Last Login: {row['days_since_login']}
- Feature Adoption: {row['feature_adoption_pct']*100:.0f}%
- Open Support Tickets: {row['support_tickets_open']}
- NPS Score: {row['nps_score']} / 10
- Months to Renewal: {row['months_to_renewal']}
- Executive Sponsor Present: {row['executive_sponsor']}
    """

    if st.button("Generate AI Summary"):
        import anthropic
        client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

        with st.spinner("Analyzing account..."):
            message = client.messages.create(
                model="claude-opus-4-20250514",
                max_tokens=300,
                messages=[{"role": "user", "content": prompt}]
            )
            summary = message.content[0].text

        st.info(summary)

#---Account Table ---
st.subheader("Account Details")
st.dataframe(
    filtered_df[[
        "company_name", "tier", "csm_owner", "industry",
        "arr", "health_score", "churn_risk",
        "days_since_login", "feature_adoption_pct",
        "nps_score", "months_to_renewal"
     ]].sort_values("health_score"),
     use_container_width=True,
     hide_index=True
)
