import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Konfigurācija
st.set_page_config(page_title="NordTech Dashboard", layout="wide")
st.title("🚀 NordTech Dashboard")

# 2. Datu ielāde
@st.cache_data
def load_data():
    df = pd.read_csv('enriched_data.csv')
    df['Date'] = pd.to_datetime(df['Date'])
    return df

df = load_data()

# 3. SIDEBAR - Filtri
st.sidebar.header("Filtri")
category = st.sidebar.multiselect("Kategorija:", options=df['Product_Category'].unique(), default=df['Product_Category'].unique())
date_range = st.sidebar.date_input("Periods:", [df['Date'].min(), df['Date'].max()])

# Filtrēšana
filtered_df = df[df['Product_Category'].isin(category)]

# 4. KPI RINDA
col1, col2, col3 = st.columns(3)
col1.metric("Ieņēmumi", f"{filtered_df['Price'].sum():,.2f} EUR")
col2.metric("Atgriezumu %", f"{(filtered_df['is_returned'].sum()/len(filtered_df)*100):.1f}%")
col3.metric("Sūdzības", int(filtered_df['has_complaint'].sum()))

# 5. VIZUĀĻI
c1, c2 = st.columns(2)
with c1:
    st.subheader("Tendence")
    st.line_chart(filtered_df.groupby('Date')['Price'].sum())
with c2:
    st.subheader("Sūdzību iemesli")
    st.bar_chart(filtered_df['Issue_Category'].value_counts())

# 6. TABULA
st.subheader("Sūdzību dati")
st.dataframe(filtered_df[filtered_df['has_complaint']==True][['Date', 'Product_Name', 'Issue_Category']].head(10))
