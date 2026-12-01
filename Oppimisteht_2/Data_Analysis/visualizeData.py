###### STREAMLIT EXAMPLE ######
import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Simple Data Explorer")

# Load data
uploaded_file = st.file_uploader("Upload CSV", type=['csv'])
if uploaded_file:
    df = pd.read_csv(uploaded_file)

# Simple controls
    x_column = st.selectbox("X axis", df.columns)
    y_column = st.selectbox("Y axis", df.columns)

# Create and display plot
    fig = px.scatter(df, x=x_column, y=y_column)
    st.plotly_chart(fig)

# Show data summary
    st.write("Data Summary:", df.describe())


# If you want to run this example, open the terminal and:
# pip install streamlit pandas plotly
# streamlit run streamlit_app.py