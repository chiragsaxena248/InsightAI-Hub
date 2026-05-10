import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# Page config
st.set_page_config(page_title="COVID-19 Dashboard", layout="wide")

# Title
st.title("🌍 COVID-19 Data Analysis Dashboard")

# Load dataset
df = pd.read_csv('pages/worldometer_snapshots_April18_to_May18.csv')

# Sidebar
st.sidebar.header("Filter Options")
country = st.sidebar.selectbox("Select Country", df['Country'].unique())

# Filtered data
country_df = df[df['Country'] == country]

# Top metrics
st.subheader(f"📊 Overview for {country}")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Cases", int(country_df['Total Cases'].max()))
col2.metric("Total Deaths", int(country_df['Total Deaths'].max()))
col3.metric("Active Cases", int(country_df['Active Cases'].max()))
col4.metric("Total Recovered", int(country_df['Total Recovered'].max()))

# Dataset preview
st.write("### Dataset Preview")
st.dataframe(country_df.head())

# Layout for charts
col1, col2 = st.columns(2)

# Total Deaths Histogram
with col1:
    st.write("### Total Deaths Distribution")
    fig1, ax1 = plt.subplots()
    sns.histplot(country_df['Total Deaths'], bins=20, ax=ax1)
    st.pyplot(fig1)

# Total Cases Histogram
with col2:
    st.write("### Total Cases Distribution")
    fig2, ax2 = plt.subplots()
    sns.histplot(country_df['Total Cases'], bins=20, ax=ax2)
    st.pyplot(fig2)

# Next row
col3, col4 = st.columns(2)

# Active Cases Histogram
with col3:
    st.write("### Active Cases Distribution")
    fig3, ax3 = plt.subplots()
    sns.histplot(country_df['Active Cases'], bins=20, ax=ax3)
    st.pyplot(fig3)

# Total Recovered Histogram
with col4:
    st.write("### Total Recovered Distribution")
    fig4, ax4 = plt.subplots()
    sns.histplot(country_df['Total Recovered'], bins=20, ax=ax4)
    st.pyplot(fig4)

# Line chart (trend)
st.write("### 📈 Trend Over Time")
st.line_chart(country_df[['Total Cases', 'Total Deaths', 'Total Recovered']])

# Missing values
st.write("### Missing Values in Dataset")
st.write(df.isnull().sum())

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using Streamlit")