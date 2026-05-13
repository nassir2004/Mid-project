import streamlit as st
import pandas as pd


st.set_page_config(
    page_title="FIFA 25 Scouting Hub",
    page_icon="⚽",
    layout="wide"
)


import os

@st.cache_data
def load_data():
    return pd.read_csv('Cleaned_df.csv')

df =load_data()


st.title("⚽ FIFA 25 Professional Analytics Dashboard")
st.markdown("""
Welcome to the **Ultimate Scouting Hub**. This project leverages data science to analyze 
over 17,000+ players from the FIFA 25 dataset. As a Mechatronics Engineer, I've applied 
data cleaning and feature engineering to turn raw data into actionable football insights.
""")

st.markdown("---")

st.image(
    "https://www.notebookcheck.net/fileadmin/Notebooks/News/_nc4/EA-Sports-FC-25-logo42.jpg", 
    caption="FIFA 25 Analytics Hub", 
    use_container_width=True
)

st.markdown("---")

st.subheader("📊 Global Market Snapshot")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Players", f"{len(df):,}")
with col2:
    total_val = df['Value_€M'].sum()
    st.metric("Total Market Value", f"€{total_val/1000:.1f}B")
with col3:
    avg_age = df['Age'].mean()
    st.metric("Average Player Age", f"{avg_age:.1f} Years")
with col4:
    total_leagues = df['Club_League_Name'].nunique()
    st.metric("Leagues Analyzed", total_leagues)

st.markdown("---")


st.subheader("🛠️ Engineered Features")
st.write("I have enhanced the dataset with custom features to provide deeper insights:")

fe_col1, fe_col2 = st.columns(2)
with fe_col1:
    st.success("**Years in Club:** Calculated the duration each player has stayed in their current club.")
    st.success("**Contract Status:** Classified players into 'Contracted' or 'Free Agents'.")
with fe_col2:
    st.success("**Release Clause Analysis:** Optimized financial data for better valuation insights.")
    st.success("**Position Grouping:** Categorized players by their best tactical positions.")

st.markdown("---")


with st.expander("🔍 Click here to preview the Cleaned Dataset"):
    st.dataframe(df.head(20), use_container_width=True)

# 7. الـ Footer
st.sidebar.success("Select a page above to start your analysis!")
st.sidebar.markdown("---")
st.sidebar.write("Developed by: **Nassir Afifi**")
st.sidebar.write("Ain Shams University - Mechatronics")
