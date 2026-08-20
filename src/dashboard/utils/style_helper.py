import streamlit as st

def apply_custom_css():
    """Inject premium CSS styling into Streamlit application."""
    st.markdown("""
    <style>
    /* Global Container Padding */
    .main .block-container {
        padding-top: 1.8rem;
        padding-bottom: 3rem;
        max-width: 95%;
    }
    
    /* Header Card Styling */
    .profile-header-card {
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        border-radius: 16px;
        padding: 24px;
        color: #ffffff;
        margin-bottom: 24px;
        box-shadow: 0 10px 25px -5px rgba(15, 23, 42, 0.2);
        display: flex;
        align-items: center;
        gap: 20px;
    }
    
    /* Metric Card Custom Styling */
    div[data-testid="stMetric"] {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 16px;
        box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.05);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    div[data-testid="stMetric"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px 0 rgba(0, 0, 0, 0.08);
    }
    div[data-testid="stMetricLabel"] {
        font-size: 0.85rem !important;
        font-weight: 600 !important;
        color: #64748b !important;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    div[data-testid="stMetricValue"] {
        font-size: 1.4rem !important;
        font-weight: 700 !important;
        color: #0f172a !important;
    }
    
    /* Custom Badges */
    .badge {
        display: inline-block;
        padding: 4px 10px;
        border-radius: 6px;
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    .badge-primary { background: #eff6ff; color: #2563eb; border: 1px solid #bfdbfe; }
    .badge-success { background: #f0fdf4; color: #16a34a; border: 1px solid #bbf7d0; }
    .badge-warning { background: #fffbeb; color: #d97706; border: 1px solid #fef3c7; }
    .badge-danger { background: #fef2f2; color: #dc2626; border: 1px solid #fecaca; }
    .badge-dark { background: #f8fafc; color: #334155; border: 1px solid #cbd5e1; }
    
    /* Tab Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        border-bottom: 2px solid #e2e8f0;
    }
    .stTabs [data-baseweb="tab"] {
        height: 48px;
        white-space: pre-wrap;
        border-radius: 8px 8px 0 0;
        font-weight: 600;
        font-size: 0.9rem;
        color: #64748b;
        padding: 0 16px;
    }
    .stTabs [aria-selected="true"] {
        color: #2563eb !important;
        border-bottom: 3px solid #2563eb !important;
        background: transparent !important;
    }
    
    /* Table Styling */
    .kv-table {
        width: 100%;
        border-collapse: collapse;
        margin: 10px 0;
    }
    .kv-table td {
        padding: 12px 16px;
        border-bottom: 1px solid #f1f5f9;
        font-size: 0.95rem;
    }
    .kv-table td.label {
        font-weight: 600;
        color: #475569;
        width: 35%;
        background-color: #f8fafc;
    }
    .kv-table td.value {
        color: #0f172a;
        font-weight: 500;
    }
    </style>
    """, unsafe_allow_html=True)
