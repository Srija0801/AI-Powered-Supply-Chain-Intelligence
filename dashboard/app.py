import streamlit as st
from components.overview import render as render_overview
from components.forecasting import render as render_forecasting
from components.inventory_optimization import render as render_inventory
from components.inventory_alerts import render as render_alerts
from components.model_performance import render as render_performance

# Load custom CSS
from pathlib import Path

css_path = Path(__file__).parent / "assets" / "style.css"

with open(css_path, encoding="utf-8") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

st.set_page_config(
    page_title="Supply Chain Intelligence",
    page_icon="📦",
    layout="wide"
)

# Sidebar
st.sidebar.title("📦 Supply Chain AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "Executive Overview",
        "Demand Forecasting",
        "Inventory Optimization",
        "Inventory Alerts",
        "Model Performance"
    ]
)

with st.sidebar.expander("ℹ️ About this Project", expanded=False):

    st.markdown("**Supply Chain Intelligence**")

    st.caption(
        "AI-powered demand forecasting and inventory "
        "optimization using the M5 Retail Dataset."
    )

    st.markdown("**Technology Stack**")

    st.caption(
        "Python | LightGBM | Pandas | DuckDB | "
        "Plotly | Streamlit"
    )

    st.divider()

    st.caption("Machine Learning Portfolio Project")

# Main content
st.title("AI-Powered Supply Chain Intelligence")
st.write(f"Welcome to the **{page}** section.")

# Executive Overview

if page == "Executive Overview":

    render_overview()
    

# Other pages
elif page == "Demand Forecasting":
    
    render_forecasting()


elif page == "Inventory Optimization":

   render_inventory()



elif page == "Inventory Alerts":

    render_alerts()



elif page == "Model Performance":

    render_performance()