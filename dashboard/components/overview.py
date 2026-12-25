import streamlit as st
import pandas as pd
import plotly.express as px


def render():

    st.header("Executive Overview")

    # KPI Cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Product-Store Combinations", "30,490")
    col2.metric("Historical Sales Records", "58.33M")
    col3.metric("Forecasting Model", "LightGBM")
    col4.metric("Inventory Combinations", "300")

    st.divider()

    # Project Summary
    st.subheader("Project Summary")

    st.write("""
    This platform uses machine learning to forecast product demand
    and support inventory replenishment decisions.

    **Key capabilities:**
    - Demand forecasting using LightGBM
    - Forecast error analysis
    - Inventory reorder point calculation
    - Safety stock optimization
    - Forecast-driven inventory comparison
    """)

    st.divider()

    # Category-wise Sales Analysis
    st.subheader("Category-wise Sales Analysis")

    category_sales = pd.DataFrame({
        "Category": ["FOODS", "HOUSEHOLD", "HOBBIES"],
        "Sales": [26592, 18371, 7845]
    })

    col1, col2 = st.columns(2)

    # Donut Chart
    with col1:

        fig_pie = px.pie(
            category_sales,
            names="Category",
            values="Sales",
            title="Sales Distribution",
            hole=0.50,
            color="Category",
            color_discrete_map={
                "FOODS": "#2563EB",
                "HOUSEHOLD": "#60A5FA",
                "HOBBIES": "#F97316"
            }
        )

        fig_pie.update_traces(
            textposition="inside",
            textinfo="label+percent",
            textfont_size=13,
            marker=dict(
                line=dict(color="white", width=2)
            )
        )

        fig_pie.update_layout(
            showlegend=False,
            height=380,
            margin=dict(l=20, r=20, t=55, b=20),
            paper_bgcolor="white",
            plot_bgcolor="white"
        )

        st.plotly_chart(fig_pie, use_container_width=True)

    # Bar Chart
    with col2:

        fig_bar = px.bar(
            category_sales,
            x="Category",
            y="Sales",
            title="Sales by Category",
            text="Sales",
            color="Category",
            color_discrete_map={
                "FOODS": "#2563EB",
                "HOUSEHOLD": "#60A5FA",
                "HOBBIES": "#F97316"
            }
        )

        fig_bar.update_traces(
            textposition="outside",
            textfont_size=12
        )

        fig_bar.update_layout(
            showlegend=False,
            height=380,
            margin=dict(l=20, r=20, t=55, b=35),
            paper_bgcolor="white",
            plot_bgcolor="white",
            xaxis_title="Category",
            yaxis_title="Sales"
        )

        st.plotly_chart(fig_bar, use_container_width=True)

    st.divider()

    # Continue with your existing Key Business Insights section here

    st.subheader("Key Business Insights")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Lumpy Demand Products",
            "95.15%",
            help="Most product-store combinations have irregular demand."
        )

    with col2:
        st.metric(
            "Forecast-Driven Reorder Points",
            "+5.56%",
            help="Average increase compared with historical policy."
        )

    with col3:
        st.metric(
            "Potential Demand Coverage",
            "93.00%",
            help="Coverage proxy for the sampled 300 combinations."
        )

    st.info("""
    **Business takeaway:** Demand forecasting can help identify
    changing replenishment requirements. The forecast-driven
    inventory policy improved the potential demand coverage proxy
    from 92.33% to 93.00% in the sampled evaluation.

    This is a proxy comparison, not a measured reduction in actual
    stockouts.
    """)