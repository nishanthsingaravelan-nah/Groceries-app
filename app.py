import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="Weekly Meal Planner",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Remove streamlit default chrome
st.markdown("""
<style>
    #MainMenu, header, footer {visibility: hidden;}
    .block-container {padding: 0 !important; max-width: 100% !important;}
    [data-testid="stAppViewContainer"] {padding: 0 !important;}
</style>
""", unsafe_allow_html=True)

html_content = Path("index.html").read_text(encoding="utf-8")
components.html(html_content, height=920, scrolling=False)
