import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title = "Dash Covid",
                   layout = "wide")

df = pd.read_csv("/content/WHO_time_series.csv")

st.title("DASHBOARD: Visualizaçao dos dados de Covid-19 em 2020")
