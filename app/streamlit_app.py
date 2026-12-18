"""Streamlit explorer for uploaded CPCB station-hour CSV files."""
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Urban Smog Early Warning", page_icon="🌫️", layout="wide")
st.title("Urban Smog Early-Warning System")
st.caption("Historical data explorer — prototype only; not an official CPCB alert service.")
file = st.file_uploader("Upload station_hour.csv", type=["csv"])
if file is None:
    st.info("Upload the CPCB station_hour.csv file to explore historical observations.")
    st.stop()
usecols = lambda c: c in {"StationId","Datetime","PM2.5","AQI","AQI_Bucket"}
df = pd.read_csv(file, usecols=usecols, low_memory=False)
df["Datetime"] = pd.to_datetime(df["Datetime"], errors="coerce")
for c in ["PM2.5","AQI"]: 
    if c in df: df[c] = pd.to_numeric(df[c], errors="coerce")
left,right = st.columns(2)
left.metric("Records loaded", f"{len(df):,}")
right.metric("Monitoring stations", f"{df.StationId.nunique():,}" if "StationId" in df else "N/A")
metric = st.selectbox("Metric", [c for c in ["PM2.5","AQI"] if c in df.columns])
if "Datetime" in df and metric:
    chart = df.dropna(subset=["Datetime",metric]).groupby("Datetime",as_index=False)[metric].median()
    st.plotly_chart(px.line(chart,x="Datetime",y=metric,title=f"Hourly median {metric}"),use_container_width=True)
if "AQI_Bucket" in df:
    st.subheader("Source AQI category counts")
    st.bar_chart(df["AQI_Bucket"].fillna("Missing").value_counts())
st.warning("This view displays historical source observations only. It does not calculate official CPCB AQI, generate forecasts, or issue GRAP recommendations.")
