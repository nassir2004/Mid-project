import streamlit as st
import pandas as pd
import plotly.express as px


st.set_page_config(page_title="Financial Analysis", layout="wide")


import os

@st.cache_data
def load_data():
    # بيحدد المسار الحالي للملف اللي إنت فاتحه
    current_dir = os.path.dirname(__file__)
    
    # لو إنت جوه فولدر pages، اخرج خطوة لورا وهات الملف
    if "pages" in current_dir:
        file_path = os.path.join(current_dir, "..", "Cleaned_df.csv")
    else:
        # لو إنت برا (في Home.py)، هات الملف من جنبك علطول
        file_path = os.path.join(current_dir, "Cleaned_df.csv")
        
    return pd.read_csv(file_path)

df = load_data()

# ---------------------------------------------------------

df['Contract_Status'] = df['Contract_Remaining_Years'].apply(lambda x: 'Free Agent' if x == 0 else 'Contracted')
# ---------------------------------------------------------

st.title("💰 Financial & Market Value Insights")
st.markdown("Analyzing how skills and age translate into market value and wages.")


st.sidebar.header("Filter Options")
all_leagues = df['Club_League_Name'].unique()
selected_leagues = st.sidebar.multiselect("Select Leagues to analyze:", 
                                         options=all_leagues, 
                                         default=all_leagues[:3])


filtered_df = df[df['Club_League_Name'].isin(selected_leagues)]


col1, col2 = st.columns(2)

with col1:
    st.subheader("Overall Rating vs Value")
    
    fig_scatter = px.scatter(filtered_df, x='Overall_Rating', y='Value_€M', 
                             color='Age', hover_name='Name',
                             trendline="lowess",
                             template='plotly_dark',
                             color_continuous_scale='Viridis')
    st.plotly_chart(fig_scatter, use_container_width=True)

with col2:
    st.subheader("Wage Distribution by Contract Status")
    
    fig_box = px.box(filtered_df, x='Contract_Status', y='Wage_€K', 
                     color='Contract_Status',
                     template='plotly_dark')
    st.plotly_chart(fig_box, use_container_width=True)

st.markdown("---")


st.subheader("📍 Feature Correlation Matrix")
st.write("This map shows how different attributes are logically linked across the entire dataset.")


num_df = df.select_dtypes(include=['number'])
corr = num_df.corr()

fig_heat = px.imshow(corr, text_auto=".2f", 
                    aspect="auto", 
                    color_continuous_scale='RdBu_r',
                    template='plotly_dark')
st.plotly_chart(fig_heat, use_container_width=True)