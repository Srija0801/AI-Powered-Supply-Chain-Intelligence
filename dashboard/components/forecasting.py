import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

from utils.data_loader import load_forecast_predictions


def render():

    st.header("Demand Forecasting")


    try:
        forecast_df = load_forecast_predictions()

                # Calculate forecast accuracy metrics
        actual = forecast_df["target_sales"].to_numpy()
        predicted = forecast_df["predicted_sales"].to_numpy()

        mae = np.mean(np.abs(actual - predicted))

        rmse = np.sqrt(np.mean((actual - predicted) ** 2))

        wape = (
            np.sum(np.abs(actual - predicted))
            / np.sum(actual)
        ) * 100

        bias = (
            (np.sum(predicted) - np.sum(actual))
            / np.sum(actual)
        ) * 100

        st.subheader("Forecast Accuracy")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("MAE", f"{mae:.4f}")
        col2.metric("RMSE", f"{rmse:.4f}")
        col3.metric("WAPE", f"{wape:.2f}%")
        col4.metric("Bias", f"{bias:+.2f}%")

        st.subheader("LightGBM Forecast Predictions")

        st.subheader("Actual vs Predicted Demand")

        # Aggregate demand across all 300 product-store combinations
        horizon_summary = (
            forecast_df.groupby("horizon", as_index=False)
            .agg(
                actual_demand=("target_sales", "sum"),
                predicted_demand=("predicted_sales", "sum")
            )
        )

        # Convert to long format for plotting
        horizon_plot = horizon_summary.melt(
            id_vars="horizon",
            value_vars=["actual_demand", "predicted_demand"],
            var_name="Demand Type",
            value_name="Sales"
        )

        fig = px.line(
            horizon_plot,
            x="horizon",
            y="Sales",
            color="Demand Type",
            markers=True,
            title="Actual vs Predicted Demand Across 28 Days"
        )

        fig.update_layout(
            xaxis_title="Forecast Horizon (Days)",
            yaxis_title="Total Demand",
            legend_title="Demand Type"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Forecast Summary")

        st.dataframe(
            horizon_summary,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.subheader("Forecast Error by Horizon")

        horizon_errors = (
            forecast_df.groupby("horizon", as_index=False)
            .agg(
                MAE=("absolute_error", "mean"),
                RMSE=("signed_error", lambda x: np.sqrt(np.mean(x ** 2)))
            )
        )

        fig_error = px.line(
            horizon_errors,
            x="horizon",
            y=["MAE", "RMSE"],
            markers=True,
            title="Forecast Error Across 28 Days"
        )

        fig_error.update_layout(
            xaxis_title="Forecast Horizon (Days)",
            yaxis_title="Prediction Error"
        )

        st.plotly_chart(fig_error, use_container_width=True)

        st.divider()

        st.subheader("Forecast Performance by Category")

        category_errors = (
            forecast_df.merge(
                forecast_df[["id"]].drop_duplicates(),
                on="id"
            )
        )

        category_errors["category"] = (
            category_errors["item_id"].str.split("_").str[0]
        )

        category_summary = (
            category_errors.groupby("category")
            .apply(
                lambda group: pd.Series({
                    "MAE": group["absolute_error"].mean(),
                    "WAPE": (
                        group["absolute_error"].sum()
                        / group["target_sales"].sum()
                    ) * 100
                }),
                include_groups=False
            )
            .reset_index()
        )

        fig_category = px.bar(
            category_summary,
            x="category",
            y="WAPE",
            text="WAPE",
            title="WAPE by Product Category",
            labels={
                "category": "Product Category",
                "WAPE": "WAPE (%)"
            }
        )

        fig_category.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="outside"
        )

        st.plotly_chart(
            fig_category,
            use_container_width=True
        )
        st.subheader("Category Performance Details")

        st.dataframe(
            category_summary.round(3),
            use_container_width=True,
            hide_index=True
        )

      

    except Exception as e:
        st.error(f"Unable to load forecast predictions: {e}")
