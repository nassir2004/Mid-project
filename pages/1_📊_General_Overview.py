import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="General Overview", layout="wide")

import os

@st.cache_data
def load_data():
    # بيحدد المسار الحالي للملف اللي إنت فاتحه
    current_dir = os.path.dirname(__file__)
    
    # لو إنت جوه فولدر pages، اخرج خطوة لورا وهات الملف
    if "pages" in current_dir:
        file_path = os.path.join(current_dir, "..", "cleaned_df.csv")
    else:
        # لو إنت برا (في Home.py)، هات الملف من جنبك علطول
        file_path = os.path.join(current_dir, "cleaned_df.csv")
        
    return pd.read_csv(file_path)

df = load_data()

st.title("📊 General Players Overview")
st.markdown("Exploring the demographics and basic distributions of the dataset.")


col1, col2 = st.columns(2)

with col1:
    st.subheader("Age Distribution")
    fig_age = px.histogram(df, x='Age', nbins=20, 
                           color_discrete_sequence=['#2ecc71'], 
                           template='plotly_dark',
                           marginal='box')
    st.plotly_chart(fig_age, use_container_width=True)

with col2:
    st.subheader("Preferred Foot")
    fig_foot = px.pie(df, names='Preferred_Foot', 
                      hole=0.5,
                      color_discrete_sequence=['#3498db', '#e74c3c'],
                      template='plotly_dark')
    st.plotly_chart(fig_foot, use_container_width=True)

st.markdown("---")


st.subheader("Players Count by Position")
pos_counts = df['Best_Position'].value_counts().reset_index()
fig_pos = px.bar(pos_counts, x='Best_Position', y='count', 
                 color='count', 
                 color_continuous_scale='Greens',
                 template='plotly_dark')
st.plotly_chart(fig_pos, use_container_width=True)