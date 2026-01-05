import streamlit as st
import pandas as pd
import base64
import requests
from pathlib import Path
from api_client import recommend_actions
from api_client import correlate_ran, explain_churn_ran
from api_client import execute_mcp_action, list_mcp_actions
from config import config
from api_client import predict_churn, explain_churn, summarize_churn
from ui.styles import inject_css

# -------------------------
# Config / Assets
# -------------------------
DATA_PATH = "data/telecom_customer_churn.xlsx"
LOGO_PATH = "app/ui/assets/commscom_logo.png"

LEAKAGE_COLUMNS = [
    "Customer Status",
    "Churn Category",
    "Churn Reason",
    "Customer ID",
]


def get_logo_base64() -> str:
    """Convert logo to base64 for HTML embedding."""
    try:
        with open(LOGO_PATH, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except FileNotFoundError:
        return ""


def render_header():
    """Render the professional header with logo."""
    logo_b64 = get_logo_base64()
    logo_src = f"data:image/png;base64,{logo_b64}" if logo_b64 else ""
    
    logo_html = f'<img src="{logo_src}" class="portal-logo"/>' if logo_src else ""
    
    st.markdown(
        f"""
        <div class="portal-header-container">
            {logo_html}
            <div class="portal-text">
                <div class="portal-title">Support Intelligence Portal</div>
                <div class="portal-subtitle">AI-powered decision support for customer operations</div>
            </div>
            <div class="portal-badge">Enterprise</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# -------------------------
# Main Tab
# -------------------------
def churn_tab():
    df = pd.read_excel(DATA_PATH)

    # Initialize session state for analysis results
    if "analysis_results" not in st.session_state:
        st.session_state.analysis_results = None
    if "analyzed_customer_id" not in st.session_state:
        st.session_state.analyzed_customer_id = None

    # Customer Selection Section
    st.markdown(
        """
        <div class="section-header">
            <div class="section-icon">👤</div>
            <div class="section-title">Customer Selection</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns([3, 1])
    
    with col1:
        customer_id = st.selectbox(
            "Select a customer to analyze",
            df["Customer ID"].unique(),
            label_visibility="collapsed",
            placeholder="Choose a customer ID...",
        )
    
    with col2:
        run_analysis = st.button("🔍 Run Analysis", use_container_width=True)

    record = df[df["Customer ID"] == customer_id].iloc[0]

    record_payload = (
        record.drop(labels=LEAKAGE_COLUMNS)
        .replace({pd.NA: None})
        .to_dict()
    )

    # Run analysis if button clicked OR if we already have results for this customer
    should_show_results = (
        run_analysis or 
        (st.session_state.analysis_results is not None and 
         st.session_state.analyzed_customer_id == customer_id)
    )

    if not should_show_results:
        # Show placeholder state
        st.markdown(
            """
            <div class="content-card" style="text-align: center; padding: 3rem 2rem; color: var(--text-muted);">
                <div style="font-size: 2.5rem; margin-bottom: 1rem;">📊</div>
                <div style="font-size: 1rem; font-weight: 500; margin-bottom: 0.5rem;">Ready to Analyze</div>
                <div style="font-size: 0.875rem;">Select a customer and click "Run Analysis" to view churn predictions and insights.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        return

    # -------------------------
    # Inference (only run if button clicked or customer changed)
    # -------------------------
    if run_analysis or st.session_state.analyzed_customer_id != customer_id:
        with st.spinner("Running churn model and AI analysis..."):
            pred_resp = predict_churn(
                config.get("models", "churn", "endpoint"),
                record_payload,
            )

            pred = pred_resp["predictions"][0]
            churn_prob = pred_resp.get("probabilities", [None])[0]

            explain = explain_churn(
                config.get("models", "churn", "explain_endpoint"),
                record_payload,
            )

            top_features = explain.get("top_features", [])

            summary = summarize_churn(
                config.get("models", "churn", "summarize_endpoint"),
                {
                    "customer_id": customer_id,
                    "prediction": pred,
                    "probability": churn_prob,
                    "top_features": top_features,
                },
            )

            actions = recommend_actions(
                config.get("models", "churn", "actions_endpoint"),
                {
                    "customer_id": customer_id,
                    "prediction": pred,
                    "probability": churn_prob,
                    "top_features": top_features,
                },
            )

            ran_corr = correlate_ran(
                config.get("models", "ran", "correlate_endpoint"),
                {"customer_id": customer_id},
            )

            ran_explain = explain_churn_ran(
                config.get("models", "ran", "explain_endpoint"),
                {
                    "customer_id": customer_id,
                    "churn_probability": churn_prob,
                    "churn_drivers": [f["feature"] for f in top_features],
                    "network_impact": ran_corr["network_impact"],
                    "kpi_issues": ran_corr["kpi_issues"],
                    "affected_cells": ran_corr["affected_cells"],
                },
            )

            # Store results in session state
            st.session_state.analysis_results = {
                "pred": pred,
                "churn_prob": churn_prob,
                "top_features": top_features,
                "summary": summary,
                "actions": actions,
                "ran_corr": ran_corr,
                "ran_explain": ran_explain,
            }
            st.session_state.analyzed_customer_id = customer_id

    # Retrieve results from session state
    results = st.session_state.analysis_results
    pred = results["pred"]
    churn_prob = results["churn_prob"]
    top_features = results["top_features"]
    summary = results["summary"]
    actions = results["actions"]
    ran_corr = results["ran_corr"]
    ran_explain = results["ran_explain"]

    # -------------------------
    # Decision Summary
    # -------------------------
    st.markdown(
        """
        <div class="section-header">
            <div class="section-icon">📈</div>
            <div class="section-title">Decision Summary</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if churn_prob is not None:
        if churn_prob > 0.7:
            risk_level = "High"
            risk_class = "danger"
        elif churn_prob > 0.4:
            risk_level = "Medium"
            risk_class = "warning"
        else:
            risk_level = "Low"
            risk_class = "success"
    else:
        risk_level = "Unknown"
        risk_class = ""

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Churn Risk Level</div>
                <div class="metric-value-{risk_class}">{risk_level}</div>
                <div class="metric-subtext">Based on ML prediction</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with c2:
        prob_display = f"{churn_prob:.1%}" if churn_prob is not None else "N/A"
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Churn Probability</div>
                <div class="metric-value">{prob_display}</div>
                <div class="metric-subtext">Confidence score</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with c3:
        pred_text = "Likely to Churn" if pred == 1 else "Likely to Stay"
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Prediction</div>
                <div class="metric-value">{pred_text}</div>
                <div class="metric-subtext">Binary classification</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # -------------------------
    # Two Column Layout: Risk Factors + AI Summary
    # -------------------------
    col_left, col_right = st.columns([1, 1])

    with col_left:
        st.markdown(
            """
            <div class="section-header">
                <div class="section-icon">⚠️</div>
                <div class="section-title">Key Risk Drivers</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if not top_features:
            st.markdown(
                """
                <div class="content-card">
                    <div style="color: var(--text-muted); text-align: center; padding: 1rem;">
                        No dominant risk factors identified for this customer.
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            factors_html = ""
            for f in top_features:
                icon = "📈" if f["impact"] > 0 else "📉"
                direction_class = "increase" if f["impact"] > 0 else "decrease"
                factors_html += f"""
                <div class="risk-factor risk-factor-{direction_class}">
                    <div class="risk-icon">{icon}</div>
                    <div class="risk-content">
                        <div class="risk-feature">{f['feature']}</div>
                        <div class="risk-direction">{f['direction']}</div>
                    </div>
                </div>
                """
            
            st.markdown(
                f"""
                <div class="content-card">
                    {factors_html}
                </div>
                """,
                unsafe_allow_html=True,
            )

    with col_right:
        st.markdown(
            """
            <div class="section-header" style="justify-content: space-between;">
                <div style="display: flex; align-items: center; gap: 0.625rem;">
                    <div class="section-icon">🤖</div>
                    <div class="section-title">AI Analysis</div>
                </div>
                <div style="font-size: 0.8125rem; color: #64748b; font-weight: 500;">
                    Powered by Red Hat Model as a Service
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        summary_text = summary.get("summary", "Summary unavailable")
        st.markdown(
            f"""
            <div class="content-card">
                <div class="content-card-header">
                    <div class="content-card-icon icon-ai">🧠</div>
                    <div class="content-card-title">Intelligent Summary</div>
                    <div class="model-badge">LLaMA-4 Scout 17B</div>
                </div>
                <div style="color: var(--text-secondary); line-height: 1.7; font-size: 0.9375rem;">
                    {summary_text}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # -------------------------
    # Recommended Actions
    # -------------------------
    st.markdown(
        """
        <div class="section-header">
            <div class="section-icon">🎯</div>
            <div class="section-title">Recommended Actions</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    actions_items = "".join([f"<li>{a}</li>" for a in actions["recommended_actions"]])
    st.markdown(
        f"""
        <div class="content-card">
            <ul style="margin-left: 18px;">
                {actions_items}
            </ul>
            <div class="metric-subtext">
                Confidence: {actions["confidence"]}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # -------------------------
    # Network Correlation (RAN)
    # -------------------------
    st.markdown(
        """
        <div class="section-header">
            <div class="section-icon">📡</div>
            <div class="section-title">Network Correlation (RAN)</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    impact_color = (
        "danger" if ran_corr["network_impact"] == "High"
        else "warning" if ran_corr["network_impact"] == "Medium"
        else "success"
    )

    affected_cells_str = ", ".join(ran_corr["affected_cells"])

    # Build KPI issues HTML separately
    kpi_html = ""
    if ran_corr["kpi_issues"]:
        kpi_items = "".join(f"<li>{k}</li>" for k in ran_corr["kpi_issues"])
        kpi_html = f'<ul style="margin-top: 10px; margin-left: 18px;">{kpi_items}</ul>'

    network_card_html = f"""
    <div class="content-card">
        <div class="metric-label">Network Impact</div>
        <div class="metric-value-{impact_color}">{ran_corr["network_impact"]}</div>
        <div class="metric-subtext" style="margin-top: 8px;">Affected Cell(s): {affected_cells_str}</div>
        {kpi_html}
    </div>
    """
    st.markdown(network_card_html, unsafe_allow_html=True)

    explanation_html = f"""
    <div class="content-card" style="margin-top: 12px;">
        <div class="metric-subtext">Network-aware AI Explanation</div>
        <div style="margin-top: 10px;">{ran_explain["explanation"]}</div>
    </div>
    """
    st.markdown(explanation_html, unsafe_allow_html=True)

    # -------------------------
    # Operational Action (MCP)
    # -------------------------
    st.markdown(
        """
        <div class="section-header">
            <div class="section-icon">⚡</div>
            <div class="section-title">Operational Action</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button("Create Incident Draft (MCP)", key="mcp_button"):
        with st.spinner("Creating MCP action draft..."):
            mcp_resp = execute_mcp_action(
                config.get("mcp", "execute_action_endpoint"),
                {
                    "action_type": "CREATE_JIRA_INCIDENT_DRAFT",
                    "severity": risk_level.upper(),
                    "customer_id": customer_id,
                    "context": {
                        "prediction": pred,
                        "probability": churn_prob,
                        "top_features": top_features,
                        "source": "churn+ran"
                    }
                }
            )

        st.success("✅ MCP action draft created")
        st.json(mcp_resp)

    # -------------------------
    # MCP Action Ledger
    # -------------------------
    st.markdown(
        """
        <div class="section-header">
            <div class="section-icon">📋</div>
            <div class="section-title">MCP Action Ledger</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    ledger = list_mcp_actions(
        config.get("mcp", "list_actions_endpoint")
    )

    if ledger["count"] == 0:
        st.info("No actions executed yet.")
    else:
        st.dataframe(ledger["actions"], use_container_width=True)

    # Promote buttons for draft actions
    for row in ledger["actions"]:
        if row["status"] == "draft":
            # Each button needs a unique key
            if st.button(f"Promote Action {row['id']}", key=f"promote_{row['id']}"):
                try:
                    response = requests.post(
                        config.get("mcp", "promote_action_endpoint"),
                        json={"action_id": row["id"]},
                        timeout=10  # Add timeout
                    )
                    response.raise_for_status()  # Raise exception for 4xx/5xx
                    
                    # Check if response has content before parsing JSON
                    if response.text.strip():
                        promote_resp = response.json()
                        st.success("✅ Action promoted and executed")
                        st.json(promote_resp)
                    else:
                        st.success("✅ Action promoted and executed")
                    
                    st.rerun()
                    
                except requests.exceptions.HTTPError as e:
                    st.error(f"❌ HTTP Error: {response.status_code} - {response.text[:200] if response.text else 'No response body'}")
                except requests.exceptions.JSONDecodeError:
                    st.warning(f"⚠️ Action may have succeeded but response was not JSON. Status: {response.status_code}")
                    if response.status_code == 200:
                        st.rerun()
                except requests.exceptions.ConnectionError:
                    st.error("❌ Connection error: Could not reach the MCP server")
                except requests.exceptions.Timeout:
                    st.error("❌ Request timed out")
                except requests.exceptions.RequestException as e:
                    st.error(f"❌ Request failed: {e}")
