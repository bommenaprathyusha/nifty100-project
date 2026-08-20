import streamlit as st
from utils.api import health_check, BASE_URL
from utils.style_helper import apply_custom_css

apply_custom_css()

st.title("🔗 Platform API System Status")
st.markdown("Real-time monitoring for backend microservices, database connectivity, and endpoints.")

c1, c2 = st.columns(2)
with c1:
    st.info(f"**Backend Server Base URL:** `{BASE_URL}`")

with c2:
    try:
        status = health_check()
        st.success("🟢 API Service Connected & Healthy")
        st.json(status)
    except Exception as e:
        st.warning("⚠️ API Service Disconnected (Running on SQLite Fallback)")
        st.write(str(e))
