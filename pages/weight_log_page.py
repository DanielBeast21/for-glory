# Weight Logging/Tracking Page

import streamlit as st
import altair as alt
import pandas as pd
from database.weight import init_weight_db, load_weight_data, sync_renpho_to_db

def weight_log_page():
    st.title("Weight Log")
    st.write("This will show a history of weigh ins, including body fat percentages, weight goals and predictions, etc")

    init_weight_db()

    col1, col2 = st.columns([3, 1])
    with col1:
        st.write("Click sync to fetch recent weight logs.")
    with col2:
        if st.button("🔄️ Sync", use_container_width=True):
            with st.spinner("Fetching data from Renpho API..."):
                try:
                    new_rows = sync_renpho_to_db()
                    if new_rows > 0:
                        st.success(f"Added {new_rows} new weigh-ins")
                    else:
                        st.info("Up to date")
                except Exception as e:
                    import traceback
                    traceback.print_exc()
                    st.error(f"Failed to sync: {e}")

    df = load_weight_data()

    if not df.empty:
        df["date"] = pd.to_datetime(df["date"])

        st.subheader("Weight Trend")

        chart = (
            alt.Chart(df)
            .mark_line()
            .encode(
                x=alt.X("date:T", title="Date"),
                y=alt.Y(
                    "weight:Q",
                    title="Weight (lbs)",
                    scale=alt.Scale(
                        domain=[
                            df["weight"].min() - 5,
                            df["weight"].max() + 5
                        ]
                    )
                ),
                tooltip=[
                    alt.Tooltip("date:T", title="Date"),
                    alt.Tooltip("weight:Q", title="Weight (lbs)", format=".1f")
                ]
            )
            .properties(height=400)
            .add_params(alt.selection_interval(bind="scales", encodings=["x"]))
        )

        st.altair_chart(chart, width="stretch")

        with st.expander("View Raw Historical Data"):
            st.dataframe(df.sort_values(by="date", ascending=False), width=True)
    else:
        st.warning("No data found in local database.  Initial sync required.")