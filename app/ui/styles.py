"""
Professional styling for CommsCom Support Intelligence Portal.
Modern enterprise dashboard aesthetic with brand-aligned colors.
"""

import streamlit as st
import base64
from pathlib import Path


def get_logo_base64(logo_path: str) -> str:
    """Convert logo to base64 for reliable HTML embedding."""
    try:
        with open(logo_path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except FileNotFoundError:
        return ""


def inject_css():
    """Inject professional CSS styling into the Streamlit app."""
    st.markdown(
        """
        <style>
        /* =============================================
           IMPORTS & ROOT VARIABLES
           ============================================= */
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');
        
        :root {
            --brand-blue: #2563eb;
            --brand-purple: #7c3aed;
            --brand-orange: #f97316;
            --brand-gradient: linear-gradient(135deg, #2563eb 0%, #7c3aed 50%, #f97316 100%);
            --surface-primary: #ffffff;
            --surface-secondary: #f8fafc;
            --surface-elevated: #ffffff;
            --border-subtle: #e2e8f0;
            --border-default: #cbd5e1;
            --text-primary: #0f172a;
            --text-secondary: #475569;
            --text-muted: #94a3b8;
            --success: #10b981;
            --warning: #f59e0b;
            --danger: #ef4444;
            --radius-sm: 6px;
            --radius-md: 10px;
            --radius-lg: 16px;
            --shadow-sm: 0 1px 2px rgba(0,0,0,0.04);
            --shadow-md: 0 4px 12px rgba(0,0,0,0.06);
            --shadow-lg: 0 8px 24px rgba(0,0,0,0.08);
            --transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
        }

        /* =============================================
           GLOBAL RESETS & BASE
           ============================================= */
        .stApp {
            background: linear-gradient(180deg, #f8fafc 0%, #f1f5f9 100%);
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        }
        
        .stApp > header {
            background: transparent !important;
        }
        
        .main .block-container {
            padding: 2rem 3rem 3rem 3rem;
            max-width: 1400px;
        }
        
        /* Hide default Streamlit elements */
        #MainMenu, footer, .stDeployButton {
            display: none !important;
        }
        
        /* Override Streamlit's primary color globally */
        :root {
            --primary-color: #2563eb !important;
        }
        
        /* Fix any remaining gradient buttons */
        button[kind="primary"],
        .stButton button[kind="primary"],
        div[data-testid="stButton"] button {
            background: #2563eb !important;
            background-image: none !important;
            background-color: #2563eb !important;
        }
        
        div[data-testid="stButton"] button:hover {
            background: #1d4ed8 !important;
            background-image: none !important;
            background-color: #1d4ed8 !important;
        }

        /* =============================================
           TYPOGRAPHY
           ============================================= */
        h1, h2, h3, h4, h5, h6, .stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {
            font-family: 'Plus Jakarta Sans', sans-serif !important;
            font-weight: 600 !important;
            color: var(--text-primary) !important;
            letter-spacing: -0.02em;
        }
        
        .stMarkdown h2 {
            font-size: 1.5rem !important;
            margin-top: 0.5rem !important;
            margin-bottom: 1rem !important;
        }
        
        .stMarkdown h3 {
            font-size: 1.125rem !important;
            color: var(--text-secondary) !important;
            font-weight: 500 !important;
            margin-top: 1.5rem !important;
            margin-bottom: 0.75rem !important;
        }
        
        p, .stMarkdown p, .stText {
            color: var(--text-secondary);
            line-height: 1.6;
        }

        /* =============================================
           HEADER COMPONENT
           ============================================= */
        .portal-header-container {
            background: var(--surface-primary);
            border-radius: var(--radius-lg);
            padding: 1.25rem 1.75rem;
            margin-bottom: 1.5rem;
            box-shadow: var(--shadow-md);
            border: 1px solid var(--border-subtle);
            display: flex;
            align-items: center;
            gap: 1.25rem;
        }
        
        .portal-logo {
            width: 72px;
            height: 72px;
            object-fit: contain;
            flex-shrink: 0;
        }
        
        .portal-text {
            flex: 1;
        }
        
        .portal-title {
            font-size: 1.5rem;
            font-weight: 700;
            background: var(--brand-gradient);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin: 0;
            line-height: 1.2;
        }
        
        .portal-subtitle {
            font-size: 0.875rem;
            color: var(--text-muted);
            margin-top: 0.25rem;
        }
        
        .portal-badge {
            background: linear-gradient(135deg, #dbeafe 0%, #ede9fe 100%);
            color: var(--brand-purple);
            font-size: 0.7rem;
            font-weight: 600;
            padding: 0.35rem 0.75rem;
            border-radius: 20px;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        /* =============================================
           TABS STYLING
           ============================================= */
        .stTabs {
            background: var(--surface-primary);
            border-radius: var(--radius-lg);
            padding: 0.5rem;
            box-shadow: var(--shadow-sm);
            border: 1px solid var(--border-subtle);
            margin-bottom: 1.5rem;
        }
        
        .stTabs [data-baseweb="tab-list"] {
            gap: 0.5rem;
            background: transparent;
            padding: 0;
        }
        
        .stTabs [data-baseweb="tab"] {
            background: transparent;
            border-radius: var(--radius-md);
            padding: 0.75rem 1.25rem;
            font-weight: 500;
            color: var(--text-secondary);
            border: none;
            transition: var(--transition);
        }
        
        .stTabs [data-baseweb="tab"]:hover {
            background: var(--surface-secondary);
            color: var(--text-primary);
        }
        
        .stTabs [aria-selected="true"] {
            background: #2563eb !important;
            background-image: none !important;
            color: white !important;
            font-weight: 600 !important;
        }
        
        .stTabs [aria-selected="true"] p,
        .stTabs [aria-selected="true"] span,
        .stTabs [aria-selected="true"] div {
            color: white !important;
        }
        
        .stTabs [data-baseweb="tab-highlight"] {
            display: none;
        }
        
        .stTabs [data-baseweb="tab-border"] {
            display: none;
        }

        /* =============================================
           FORM ELEMENTS
           ============================================= */
        .stSelectbox > div > div {
            background: var(--surface-primary);
            border: 1px solid var(--border-default);
            border-radius: var(--radius-md);
            transition: var(--transition);
        }
        
        .stSelectbox > div > div:hover {
            border-color: var(--brand-blue);
        }
        
        .stSelectbox > div > div:focus-within {
            border-color: var(--brand-blue);
            box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
        }
        
        .stSelectbox label {
            font-weight: 500;
            color: var(--text-primary);
            font-size: 0.875rem;
        }
        
        /* Button Styling */
        .stButton > button {
            background: #2563eb !important;
            background-image: none !important;
            color: white !important;
            border: none !important;
            border-radius: var(--radius-md) !important;
            padding: 0.625rem 1.5rem !important;
            font-weight: 600 !important;
            font-family: 'Plus Jakarta Sans', sans-serif !important;
            transition: var(--transition) !important;
            box-shadow: var(--shadow-sm) !important;
        }
        
        .stButton > button:hover {
            background: #1d4ed8 !important;
            background-image: none !important;
            color: white !important;
            transform: translateY(-1px);
            box-shadow: var(--shadow-md) !important;
        }
        
        .stButton > button:focus {
            background: #2563eb !important;
            background-image: none !important;
            color: white !important;
            box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.3) !important;
        }
        
        .stButton > button:active {
            background: #1e40af !important;
            background-image: none !important;
            color: white !important;
        }
        
        /* Force white text on all button states */
        .stButton > button p,
        .stButton > button span,
        .stButton > button div,
        .stButton button p,
        .stButton button span,
        .stButton button div,
        div[data-testid="stButton"] button p,
        div[data-testid="stButton"] button span,
        div[data-testid="stButton"] button div,
        div[data-testid="stButton"] button {
            color: white !important;
        }
        
        .stButton > button:active {
            transform: translateY(0);
        }

        /* =============================================
           METRIC CARDS
           ============================================= */
        .metric-card {
            background: var(--surface-primary);
            border-radius: var(--radius-lg);
            padding: 1.25rem 1.5rem;
            box-shadow: var(--shadow-md);
            border: 1px solid var(--border-subtle);
            transition: var(--transition);
            height: 100%;
        }
        
        .metric-card:hover {
            box-shadow: var(--shadow-lg);
            transform: translateY(-2px);
        }
        
        .metric-label {
            font-size: 0.75rem;
            font-weight: 600;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.05em;
            margin-bottom: 0.5rem;
        }
        
        .metric-value {
            font-size: 1.75rem;
            font-weight: 700;
            color: var(--text-primary);
            line-height: 1.2;
        }
        
        .metric-value-success {
            font-size: 1.75rem;
            font-weight: 700;
            color: var(--success);
            line-height: 1.2;
        }
        
        .metric-value-warning {
            font-size: 1.75rem;
            font-weight: 700;
            color: var(--warning);
            line-height: 1.2;
        }
        
        .metric-value-danger {
            font-size: 1.75rem;
            font-weight: 700;
            color: var(--danger);
            line-height: 1.2;
        }
        
        .metric-subtext {
            font-size: 0.75rem;
            color: var(--text-muted);
            margin-top: 0.375rem;
        }

        /* =============================================
           CONTENT CARDS
           ============================================= */
        .content-card {
            background: var(--surface-primary);
            border-radius: var(--radius-lg);
            padding: 1.5rem;
            box-shadow: var(--shadow-md);
            border: 1px solid var(--border-subtle);
            margin-top: 0.75rem;
        }
        
        .content-card-header {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            margin-bottom: 1rem;
            padding-bottom: 0.75rem;
            border-bottom: 1px solid var(--border-subtle);
        }
        
        .content-card-icon {
            width: 32px;
            height: 32px;
            border-radius: var(--radius-sm);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1rem;
        }
        
        .icon-ai {
            background: linear-gradient(135deg, #dbeafe 0%, #ede9fe 100%);
        }
        
        .icon-risk {
            background: linear-gradient(135deg, #fef3c7 0%, #fee2e2 100%);
        }
        
        .content-card-title {
            font-weight: 600;
            color: var(--text-primary);
            font-size: 0.9375rem;
        }
        
        .model-badge {
            margin-left: auto;
            background: var(--surface-secondary);
            color: var(--text-muted);
            font-size: 0.6875rem;
            padding: 0.25rem 0.625rem;
            border-radius: 20px;
            font-weight: 500;
            font-family: 'JetBrains Mono', monospace;
        }

        /* =============================================
           RISK FACTORS LIST
           ============================================= */
        .risk-factor {
            display: flex;
            align-items: flex-start;
            gap: 0.75rem;
            padding: 0.75rem;
            background: var(--surface-secondary);
            border-radius: var(--radius-md);
            margin-bottom: 0.5rem;
            border-left: 3px solid var(--warning);
        }
        
        .risk-factor-increase {
            border-left-color: var(--danger);
        }
        
        .risk-factor-decrease {
            border-left-color: var(--success);
        }
        
        .risk-icon {
            font-size: 1rem;
            flex-shrink: 0;
            margin-top: 0.125rem;
        }
        
        .risk-content {
            flex: 1;
        }
        
        .risk-feature {
            font-weight: 600;
            color: var(--text-primary);
            font-size: 0.875rem;
        }
        
        .risk-direction {
            color: var(--text-muted);
            font-size: 0.75rem;
            margin-top: 0.125rem;
        }

        /* =============================================
           SECTION HEADERS
           ============================================= */
        .section-header {
            display: flex;
            align-items: center;
            gap: 0.625rem;
            margin-bottom: 1rem;
            margin-top: 1.5rem;
        }
        
        .section-icon {
            width: 28px;
            height: 28px;
            background: #2563eb;
            border-radius: var(--radius-sm);
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-size: 0.875rem;
        }
        
        .section-title {
            font-size: 1rem;
            font-weight: 600;
            color: var(--text-primary);
        }

        /* =============================================
           SPINNER & LOADING
           ============================================= */
        .stSpinner > div {
            border-color: var(--brand-blue) transparent transparent transparent;
        }

        /* =============================================
           DIVIDER
           ============================================= */
        hr {
            border: none;
            height: 1px;
            background: var(--border-subtle);
            margin: 1.5rem 0;
        }

        /* =============================================
           INFO MESSAGE
           ============================================= */
        .stAlert {
            background: var(--surface-secondary);
            border: 1px solid var(--border-subtle);
            border-radius: var(--radius-md);
            color: var(--text-secondary);
        }

        /* =============================================
           HIDE TITLE (we use custom header)
           ============================================= */
        .stApp h1:first-of-type {
            display: none;
        }

        /* =============================================
           ANIMATIONS
           ============================================= */
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(8px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .metric-card, .content-card {
            animation: fadeIn 0.3s ease-out forwards;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
