import streamlit as st

def apply_theme():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    html, body, [class*="css"]  {
        font-family: 'Inter', sans-serif;
        background-color: #F9FAFB;
    }

    .card {
        background-color: white;
        padding: 1.25rem;
        border-radius: 12px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.08);
        margin-bottom: 1rem;
    }

    .metric-title {
        font-size: 0.9rem;
        color: #6B7280;
        font-weight: 500;
    }

    .metric-value-good {
        font-size: 2.2rem;
        font-weight: 700;
        color: #2E7D32;
    }

    .metric-value-bad {
        font-size: 2.2rem;
        font-weight: 700;
        color: #C62828;
    }

    .metric-subtext {
        font-size: 0.85rem;
        color: #6B7280;
    }
    </style>
    """, unsafe_allow_html=True)
