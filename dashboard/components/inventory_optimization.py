import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_inventory_summary


def render():

    st.header("Inventory Optimization")


    try:
        inventory_summary = load_inventory_summary()

        # Extract actual values from CSV
        total_row = inventory_summary[
            inventory_summary["metric"] == "Total reorder point"
        ].iloc[0]

        stockout_row = inventory_summary[
            inventory_summary["metric"] == "Potential stockout combinations"
        ].iloc[0]

        coverage_row = inventory_summary[
            inventory_summary["metric"] == "Potential demand coverage (%)"
        ].iloc[0]

        # Inventory Policy KPIs
        st.subheader("Inventory Policy KPIs")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Historical Reorder Point",
            f"{total_row['historical_policy']:,.0f}"
        )

        col2.metric(
            "Forecast-Driven Reorder Point",
            f"{total_row['forecast_driven_policy']:,.0f}",
            delta=f"{total_row['difference']:+,.0f}"
        )

        col3.metric(
            "Forecast Demand Coverage",
            f"{coverage_row['forecast_driven_policy']:.2f}%",
            delta=f"{coverage_row['difference']:+.2f} pp"
        )

        col4.metric(
            "Potential Stockout Combinations",
            f"{stockout_row['forecast_driven_policy']:,.0f}",
            delta=f"{stockout_row['difference']:+,.0f}",
            delta_color="inverse"
        )

        # Policy Comparison Table
        st.subheader("Inventory Policy Comparison")

        st.dataframe(
            inventory_summary,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        # Reorder Point Comparison Chart
        st.subheader("Reorder Point Comparison")

        reorder_data = pd.DataFrame({
            "Policy": [
                "Historical Policy",
                "Forecast-Driven Policy"
            ],
            "Total Reorder Point": [
                total_row["historical_policy"],
                total_row["forecast_driven_policy"]
            ]
        })

        fig = px.bar(
            reorder_data,
            x="Policy",
            y="Total Reorder Point",
            text="Total Reorder Point",
            title="Historical vs Forecast-Driven Reorder Point",
            color="Policy",
            color_discrete_map={
                "Historical Policy": "#2563EB",
                "Forecast-Driven Policy": "#F97316"
            }
        )

        fig.update_traces(
            textposition="outside",
            textfont_size=13
        )

        fig.update_layout(
            showlegend=False,
            height=400,
            paper_bgcolor="white",
            plot_bgcolor="white",
            margin=dict(l=20, r=20, t=55, b=35),
            xaxis_title="Inventory Policy",
            yaxis_title="Total Reorder Point"
        )

        st.plotly_chart(fig, use_container_width=True)

    except Exception as e:
        st.error(f"Unable to load inventory results: {e}")

