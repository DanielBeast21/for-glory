import streamlit as st
from dotenv import load_dotenv

import sys
print(sys.executable)

# Pages
from pages.dashboard import dashboard
from pages.weight_log_page import weight_log_page
from pages.lift_planner import lift_planner
from pages.lift_log import lift_log

load_dotenv()

dash = st.Page(dashboard, title="Overview", default=True)
weight = st.Page(weight_log_page, title="Weight history")
planner = st.Page(lift_planner, title="lift planner")
lift_logger = st.Page(lift_log, title="lift log")

pg = st.navigation([dash, weight, planner, lift_logger])

pg.run()