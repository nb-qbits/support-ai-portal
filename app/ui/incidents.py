import streamlit as st

def incidents_tab():
    st.subheader("AI-Led Troubleshooting")

    st.write(
        "AI analysis indicates customer churn risk is linked to "
        "recent network congestion in the serving area."
    )

    q = st.text_input("Ask the AI analyst")

    if q:
        st.write("AI:", "This issue is affecting multiple customers in the same cell.")
