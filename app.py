import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Ad Campaign Dashboard", layout="wide")

st.title("📊 Ad Campaign Performance Dashboard")
st.write("Upload an ad campaign CSV or click below to generate sample data.")

# Option to use sample data directly
if st.button("Load Sample Ad Data"):
    sample_data = {
        'campaign_id': ['Camp_A', 'Camp_B', 'Camp_C', 'Camp_D'],
        'impressions': [1000, 5000, 2000, 8000],
        'clicks': [20, 50, 5, 120],
        'spend': [50.0, 150.0, 40.0, 200.0]
    }
    df = pd.DataFrame(sample_data)
else:
    uploaded_file = st.file_uploader("Upload Campaign CSV", type=["csv"])
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
    else:
        df = None

if df is not None:
    # Metric Calculations
    df['CTR (%)'] = (df['clicks'] / df['impressions']) * 100
    df['CPC ($)'] = df['spend'] / df['clicks']
    df['CPM ($)'] = (df['spend'] / df['impressions']) * 1000
    df['Status'] = np.where(df['CTR (%)'] < 1.0, '⚠️ Flagged', '✅ Healthy')

    # KPI Summary Cards
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Spend", f"${df['spend'].sum():,.2f}")
    col2.metric("Total Clicks", f"{df['clicks'].sum():,}")
    col3.metric("Avg CTR", f"{df['CTR (%)'].mean():.2f}%")

    st.markdown("---")

    # Data Table & Alert Display
    st.subheader("Campaign Performance Summary")
    st.dataframe(df.style.format({
        'CTR (%)': '{:.2f}%',
        'CPC ($)': '${:.2f}',
        'CPM ($)': '${:.2f}',
        'spend': '${:.2f}'
    }))

    # Visual Bar Chart
    st.subheader("CTR (%) by Campaign")
    st.bar_chart(df.set_index('campaign_id')['CTR (%)'])