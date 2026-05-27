import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page Configuration
st.set_page_config(
    page_title="Customer Churn Dashboard",
    layout="wide"
)

# Load Dataset
df = pd.read_csv("Dashboard/churn_cleaned.csv")


# Sidebar Filters
st.sidebar.header("Filter Customers")

contract_filter = st.sidebar.multiselect(
    "Select Contract Type",
    options=df['Contract'].unique(),
    default=df['Contract'].unique()
)

gender_filter = st.sidebar.multiselect(
    "Select Gender",
    options=df['gender'].unique(),
    default=df['gender'].unique()
)

internet_filter = st.sidebar.multiselect(
    "Select Internet Service",
    options=df['InternetService'].unique(),
    default=df['InternetService'].unique()
)

# Filtered Data
filtered_df = df[
    (df['Contract'].isin(contract_filter)) &
    (df['gender'].isin(gender_filter)) &
    (df['InternetService'].isin(internet_filter))
]

# Dashboard Title
st.title("Customer Churn Analysis Dashboard")

st.markdown("""
This dashboard analyzes customer churn behavior and identifies key factors contributing to customer retention and drop-off.
""")

# KPI Calculations
total_customers = filtered_df.shape[0]

churned_customers = filtered_df[
    filtered_df['Churn'] == 'Yes'
].shape[0]

churn_rate = (churned_customers / total_customers) * 100

avg_monthly = filtered_df['MonthlyCharges'].mean()

# KPI Cards
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Customers",
    total_customers
)

col2.metric(
    "Churned Customers",
    churned_customers
)

col3.metric(
    "Churn Rate",
    f"{churn_rate:.2f}%"
)

col4.metric(
    "Avg Monthly Charges",
    f"${avg_monthly:.2f}"
)

st.markdown("---")

# Contract Type vs Churn
st.subheader("Contract Type vs Churn")

fig1, ax1 = plt.subplots(figsize=(8,5))

sns.countplot(
    x='Contract',
    hue='Churn',
    data=filtered_df,
    ax=ax1
)

plt.xticks(rotation=45)

st.pyplot(fig1)

# Monthly Charges Distribution
st.subheader("Monthly Charges Distribution")

fig2, ax2 = plt.subplots(figsize=(8,5))

sns.histplot(
    data=filtered_df,
    x='MonthlyCharges',
    hue='Churn',
    kde=True,
    ax=ax2
)

st.pyplot(fig2)

# Customer Group vs Churn
st.subheader("Customer Group vs Churn")

fig3, ax3 = plt.subplots(figsize=(8,5))

sns.countplot(
    x='CustomerGroup',
    hue='Churn',
    data=filtered_df,
    ax=ax3
)

st.pyplot(fig3)

# Payment Method vs Churn
st.subheader("Payment Method vs Churn")

fig4, ax4 = plt.subplots(figsize=(10,5))

sns.countplot(
    x='PaymentMethod',
    hue='Churn',
    data=filtered_df,
    ax=ax4
)

plt.xticks(rotation=45)

st.pyplot(fig4)

# Internet Service Distribution
st.subheader("Internet Service Distribution")

internet_counts = filtered_df['InternetService'].value_counts()

fig5, ax5 = plt.subplots(figsize=(6,6))

ax5.pie(
    internet_counts,
    labels=internet_counts.index,
    autopct='%1.1f%%'
)

st.pyplot(fig5)

# Feature Importance
st.subheader("Top Features Influencing Churn")
importance_data = pd.read_csv("Dashboard/feature_importance.csv")

fig6, ax6 = plt.subplots(figsize=(10,6))

sns.barplot(
    x='Importance',
    y='Feature',
    data=importance_data.head(10),
    ax=ax6
)

st.pyplot(fig6)

# Key Insights Section
st.markdown("## Key Insights")

st.markdown("""
- Month-to-month customers churn the most
- New customers are highest risk
- Higher monthly charges increase churn probability
- Customers without tech support are more likely to churn
- Long-term contract customers show better retention
""")

# Root Cause Analysis
st.markdown("## Root Cause Analysis")

st.markdown("""
The analysis suggests that customers with short-term contracts, lower tenure, and higher monthly charges are significantly more likely to churn. Lack of additional support services also contributes to customer drop-off.
""")

# Churn Prevention Playbook
st.markdown("## Churn Prevention Playbook")

playbook = pd.DataFrame({
    "Scenario": [
        "New customer with high monthly charges",
        "Month-to-month contract users",
        "High-risk customers",
        "Customers without tech support",
        "Low engagement customers"
    ],
    "Recommended Action": [
        "Offer onboarding assistance",
        "Provide annual subscription discounts",
        "Send engagement reminders",
        "Recommend support plans",
        "Offer personalized retention campaigns"
    ]
})

st.table(playbook)

# Footer
st.markdown("---")

st.markdown(
    "Created by Annisha Bassi | Customer Churn Deep Dive Project"
)