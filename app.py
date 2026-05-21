import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Energy Consumption Forecasting",
    layout="wide"
)

st.title("⚡ Energy Consumption Forecasting Dashboard")

st.markdown("""
This dashboard presents a time-series forecasting project for smart-grid energy consumption.
The project compares machine learning models and statistical forecasting methods.
""")

st.header("📊 Model Performance Comparison")

comparison = pd.DataFrame({
    "Model": ["Random Forest", "Tuned XGBoost", "SARIMA"],
    "MAE": [297.49, 272.53, 492.74],
    "RMSE": [411.73, None, 699.76],
    "R² Score": [0.9960, None, 0.9897]
})

st.dataframe(comparison, use_container_width=True)

st.header("🏆 Best Model")

st.success("""
Tuned XGBoost achieved the best overall forecasting performance, with the lowest MAE.
It handled nonlinear temporal patterns better than SARIMA.
""")

st.header("📁 Upload Energy Dataset")

uploaded_file = st.file_uploader("Upload PJME_hourly.csv", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df.head(), use_container_width=True)

    df["Datetime"] = pd.to_datetime(df["Datetime"])
    df = df.set_index("Datetime")
    df = df.sort_index()

    st.subheader("Energy Consumption Over Time")

    fig, ax = plt.subplots(figsize=(12, 4))
    ax.plot(df.index, df["PJME_MW"])
    ax.set_xlabel("Date")
    ax.set_ylabel("Energy Consumption (MW)")
    ax.set_title("Energy Consumption Trend")

    st.pyplot(fig)

    st.subheader("Hourly Consumption Pattern")

    df["hour"] = df.index.hour
    hourly_avg = df.groupby("hour")["PJME_MW"].mean()

    fig2, ax2 = plt.subplots(figsize=(10, 4))
    ax2.plot(hourly_avg.index, hourly_avg.values, marker="o")
    ax2.set_xlabel("Hour of Day")
    ax2.set_ylabel("Average Consumption (MW)")
    ax2.set_title("Average Energy Consumption by Hour")

    st.pyplot(fig2)

else:
    st.info("Upload the PJME_hourly.csv file to view dataset analysis.")