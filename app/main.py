import streamlit as st
from config import config
from ui.churn import churn_tab, render_header
from ui.incidents import incidents_tab
from ui.actions import actions_tab
from ui.styles import inject_css

# -------------------------
# Page Configuration
# -------------------------
st.set_page_config(
    page_title="CommsCom | Support Intelligence Portal",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -------------------------
# Inject Styling
# -------------------------
inject_css()

# -------------------------
# Header
# -------------------------
render_header()

# -------------------------
# Main Navigation Tabs
# -------------------------
tab1, tab2, tab3 = st.tabs([
    "📊  Customer Churn Analysis",
    "🎫  Incident Management",
    "✨  Customer Experience"
])

with tab1:
    churn_tab()

with tab2:
    incidents_tab()

with tab3:
    actions_tab()
