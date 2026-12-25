import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_inventory_comparison


def render():

    st.header("Inventory Alerts")

    try:
        inventory_df = load_inventory_comparison()

        # Store filter
        st.subheader("Filter Inventory Alerts")

        available_stores = sorted(
            inventory_df["store_id"].unique()
        )

        selected_store = st.selectbox(
            "Select Store",
            ["All Stores"] + available_stores
        )

        if selected_store != "All Stores":
            inventory_df = inventory_df[
                inventory_df["store_id"] == selected_store
            ]

        # Category filter
        st.subheader("Filter by Category")

        available_categories = sorted(
            inventory_df["cat_id"].unique()
        )

        selected_category = st.selectbox(
            "Select Category",
            ["All Categories"] + available_categories
        )

        if selected_category != "All Categories":
            inventory_df = inventory_df[
                inventory_df["cat_id"] == selected_category
            ]

        # Classify inventory changes
        increased = inventory_df[
            inventory_df["reorder_point_difference"] > 0
        ]

        decreased = inventory_df[
            inventory_df["reorder_point_difference"] < 0
        ]

        unchanged = inventory_df[
            inventory_df["reorder_point_difference"] == 0
        ]

        # Alert summary
        st.subheader("Inventory Alert Summary")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Reorder Points Increased",
            len(increased)
        )

        col2.metric(
            "Reorder Points Decreased",
            len(decreased)
        )

        col3.metric(
            "No Change",
            len(unchanged)
        )

        st.divider()

        # Products requiring higher reorder points
        st.subheader("Products Requiring Higher Reorder Points")

        st.write(
            "These product-store combinations have higher "
            "forecast-driven reorder points than historical reorder points."
        )

        alert_table = increased.sort_values(
            "reorder_point_difference",
            ascending=False
        )

        if alert_table.empty:
            st.success(
                "No products require higher reorder points "
                "for the selected filters."
            )
        else:
            st.dataframe(
                alert_table[
                    [
                        "item_id",
                        "store_id",
                        "historical_reorder_point",
                        "forecast_reorder_point",
                        "reorder_point_difference"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

            st.divider()

            # Top 10 reorder point increases
            st.subheader("Top 10 Reorder Point Increases")

            top_alerts = (
                increased
                .nlargest(10, "reorder_point_difference")
                .copy()
            )

            top_alerts["product_store"] = (
                top_alerts["item_id"]
                + " | "
                + top_alerts["store_id"]
            )

            fig_alerts = px.bar(
                top_alerts.sort_values(
                    "reorder_point_difference"
                ),
                x="reorder_point_difference",
                y="product_store",
                orientation="h",
                text="reorder_point_difference",
                title="Largest Forecast-Driven Reorder Point Increases",
                color_discrete_sequence=["#2563EB"]
            )

            fig_alerts.update_traces(
                textposition="outside"
            )

            fig_alerts.update_layout(
                xaxis_title="Increase in Reorder Point (Units)",
                yaxis_title="Product | Store",
                height=500
            )

            st.plotly_chart(
                fig_alerts,
                use_container_width=True
            )

            # Export alerts
            st.divider()

            st.subheader("Export Inventory Alerts")

            csv_data = alert_table.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="📥 Download Inventory Alerts CSV",
                data=csv_data,
                file_name="inventory_alerts.csv",
                mime="text/csv"
            )

    except Exception as e:
        st.error(f"Unable to load inventory data: {e}")


