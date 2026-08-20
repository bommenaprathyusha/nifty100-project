import sys
from pathlib import Path
import streamlit as st

# Ensure project root and dashboard directory are in sys.path
root_dir = Path(__file__).resolve().parents[2]
dashboard_dir = Path(__file__).resolve().parent
if str(root_dir) not in sys.path:
    sys.path.insert(0, str(root_dir))
if str(dashboard_dir) not in sys.path:
    sys.path.insert(0, str(dashboard_dir))

st.set_page_config(
    page_title="Nifty100 Analytics",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

pg = st.navigation({
    "Dashboard": [
        st.Page("pages/01_home.py", title="Home", url_path="home"),
        st.Page("pages/02_profile.py", title="Profile", url_path="profile"),
        st.Page("pages/03_screener.py", title="Screener", url_path="screener"),
        st.Page("pages/04_peers.py", title="Peers", url_path="peers"),
        st.Page("pages/05_trends.py", title="Trends", url_path="trends"),
        st.Page("pages/06_sectors.py", title="Sectors", url_path="sectors"),
        st.Page("pages/07_capital.py", title="Capital", url_path="capital"),
        st.Page("pages/08_reports.py", title="Reports", url_path="reports"),
        st.Page("pages/09_ai_insights.py", title="AI Insights", url_path="ai_insights"),
        st.Page("pages/10_api_status.py", title="API Status", url_path="api_status"),
    ]
})

pg.run()