import streamlit as st
import pandas as pd
import plotly.express as px

# Set page config
st.set_page_config(page_title="Lulu Hypermarket Dubai Sales Dashboard", layout="wide")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv('lulu_dubai_sales_synthetic.csv')
    df['Transaction_Date'] = pd.to_datetime(df['Transaction_Date'])
    return df

df = load_data()

# Sidebar - Title and Logo placeholder
st.sidebar.title("Lulu Hypermarket Dubai")
st.sidebar.subheader("Sales Analytics Dashboard")

# Sidebar Filters
st.sidebar.header("Filters")
location_filter = st.sidebar.multiselect("Select Location", options=df['Store_Location'].unique(), default=df['Store_Location'].unique())
category_filter = st.sidebar.multiselect("Select Category", options=df['Product_Category'].unique(), default=df['Product_Category'].unique())

# Filter data
filtered_df = df[(df['Store_Location'].isin(location_filter)) & (df['Product_Category'].isin(category_filter))]

# Main Dashboard
st.title("📊 Board Member Sales Overview")
st.markdown("---")

# Top Level Metrics
col1, col2, col3 = st.columns(3)
total_sales = filtered_df['Total_Sales_AED'].sum()
avg_transaction = filtered_df['Total_Sales_AED'].mean()
total_customers = filtered_df['Customer_ID'].nunique()

col1.metric("Total Revenue (AED)", f"{total_sales:,.2f}")
col2.metric("Avg. Transaction Value", f"{avg_transaction:,.2f}")
col3.metric("Unique Customers", total_customers)

st.markdown("---")

# Charts
c1, c2 = st.columns(2)

with c1:
    st.subheader("Sales by Product Category")
    fig_cat = px.pie(filtered_df, values='Total_Sales_AED', names='Product_Category', hole=0.4,
                     color_discrete_sequence=px.colors.sequential.RdBu)
    st.plotly_chart(fig_cat, use_container_width=True)

with c2:
    st.subheader("Sales by Store Location")
    fig_loc = px.bar(filtered_df.groupby('Store_Location')['Total_Sales_AED'].sum().reset_index(),
                     x='Store_Location', y='Total_Sales_AED', color='Store_Location',
                     text_auto='.2s')
    st.plotly_chart(fig_loc, use_container_width=True)

st.subheader("Sales Trend Over Time")
fig_trend = px.line(filtered_df.groupby('Transaction_Date')['Total_Sales_AED'].sum().reset_index(),
                    x='Transaction_Date', y='Total_Sales_AED', markers=True)
st.plotly_chart(fig_trend, use_container_width=True)

# Data Table
with st.expander("View Raw Data"):
    st.dataframe(filtered_df.sort_values(by='Transaction_Date', ascending=False))