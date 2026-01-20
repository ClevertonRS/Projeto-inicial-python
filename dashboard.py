import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide", page_title="Em python")

df =  pd.read_csv("SuperStoreOrders.csv", sep=",", decimal=",")
df["order_date"] = pd.to_datetime(df["order_date"])
df = df.sort_values(df["order_date"])

