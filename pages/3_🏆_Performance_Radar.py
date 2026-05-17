import streamlit as st
import pandas as pd
import plotly.graph_objects as go


st.set_page_config(page_title="Performance Radar", layout="wide")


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

st.title("🏆 Player Performance Profiles")
st.markdown("Compare the average physical and technical skills across different playing positions.")


st.sidebar.header("Comparison Settings")
all_positions = sorted(df['Best_Position'].unique())
selected_positions = st.sidebar.multiselect(
    "Select Positions to Compare:",
    options=all_positions,
    default=['ST', 'CB', 'CAM'] 
)

if selected_positions:
    
    categories = ['Overall_Rating', 'Potential', 'Stamina', 'Skill_Moves', 'Weak_Foot']
    
    fig = go.Figure()

    for pos in selected_positions:
        
        pos_avg = df[df['Best_Position'] == pos][categories].mean().tolist()
        
        
        pos_avg += [pos_avg[0]]
        display_categories = categories + [categories[0]]
        
        fig.add_trace(go.Scatterpolar(
            r=pos_avg,
            theta=display_categories,
            fill='toself',
            name=pos
        ))

    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100] 
            )),
        showlegend=True,
        template='plotly_dark',
        height=600,
        title="Radar Chart: Skillset by Position"
    )

    st.plotly_chart(fig, use_container_width=True)
    
    
    st.subheader("Raw Averages")
    summary_df = df[df['Best_Position'].isin(selected_positions)].groupby('Best_Position')[categories].mean()
    st.table(summary_df)
    
else:
    st.warning("⚠️ Please select at least one position from the sidebar to visualize the radar chart.")

st.info("""
**Tip:** Radar charts are excellent for seeing the 'footprint' of a player's role. 
Notice how Strikers (ST) might have higher potential but Central Backs (CB) might differ in stamina profiles!
""")