import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_rolling_origin_results


def render():

    st.header("Model Performance")


    try:
        rolling_results = load_rolling_origin_results()

        # Overall Model Performance
        st.subheader("Overall Model Performance")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Average MAE",
            f"{rolling_results['MAE'].mean():.4f}"
        )

        col2.metric(
            "Average RMSE",
            f"{rolling_results['RMSE'].mean():.4f}"
        )

        col3.metric(
            "Average WAPE",
            f"{rolling_results['WAPE'].mean():.2f}%"
        )

        col4.metric(
            "Average Bias",
            f"{rolling_results['Bias'].mean():+.2f}%"
        )

        st.divider()

        # Six-Fold Validation
        st.subheader("Six-Fold Rolling-Origin Validation")

        st.caption(
            f"Evaluation period: "
            f"{rolling_results['forecast_origin'].min()} to "
            f"{rolling_results['forecast_origin'].max()} | "
            f"Validation folds: {len(rolling_results)}"
        )

        st.subheader("Validation Results")

        st.dataframe(
            rolling_results,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        # MAE vs RMSE
        st.subheader("Performance Across Validation Folds")

        fold_plot = rolling_results.melt(
            id_vars="forecast_origin",
            value_vars=["MAE", "RMSE"],
            var_name="Metric",
            value_name="Error"
        )

        fig = px.line(
            fold_plot,
            x="forecast_origin",
            y="Error",
            color="Metric",
            markers=True,
            title="MAE vs RMSE Across Six Validation Folds",
            color_discrete_map={
                "MAE": "#2563EB",
                "RMSE": "#60A5FA"
            }
        )

        fig.update_layout(
            xaxis_title="Forecast Origin",
            yaxis_title="Error",
            legend_title="Metric",
            height=420
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.divider()

        # WAPE
        st.subheader("WAPE Across Validation Folds")

        fig_wape = px.bar(
            rolling_results,
            x="forecast_origin",
            y="WAPE",
            text="WAPE",
            title="Weighted Absolute Percentage Error by Fold",
            color_discrete_sequence=["#2563EB"]
        )

        fig_wape.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="outside"
        )

        fig_wape.update_layout(
            xaxis_title="Forecast Origin",
            yaxis_title="WAPE (%)",
            height=420
        )

        st.plotly_chart(
            fig_wape,
            use_container_width=True
        )

        st.divider()

        # Forecast Bias
        st.subheader("Forecast Bias Across Validation Folds")

        fig_bias = px.bar(
            rolling_results,
            x="forecast_origin",
            y="Bias",
            text="Bias",
            title="Overforecasting vs Underforecasting",
            color_discrete_sequence=["#7C3AED"]
        )

        fig_bias.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="outside"
        )

        fig_bias.add_hline(
            y=0,
            line_dash="dash",
            line_color="red"
        )

        fig_bias.update_layout(
            xaxis_title="Forecast Origin",
            yaxis_title="Bias (%)",
            height=420
        )

        st.plotly_chart(
            fig_bias,
            use_container_width=True
        )

        st.divider()

        # Validation Methodology
        st.subheader("Validation Methodology")

        st.info("""
        **Evaluation approach:** Six-fold rolling-origin validation.

        **Experimental Setup:**
        - Forecast horizon: 28 days.
        - Product-store combinations: 300 sampled series.
        - Training strategy: Expanding-window validation.
        - Evaluation metrics: MAE, RMSE, WAPE and Bias.

        **Limitations:**
        - Results are based on a representative sample, not all 30,490 series.
        - Evaluation folds were used for early stopping.
        - An untouched test set is required for an unbiased final evaluation
          before production deployment.
        """)

    except Exception as e:
        st.error(f"Unable to load rolling-origin results: {e}")
