#customer segmentation 
import pandas as pd
import streamlit as st
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans,DBSCAN
from elbow import get_optimum_k

#page config
st.set_page_config(page_title="Customer Segmentation", page_icon="assets/logo.png")


with st.sidebar:
    st.title("Customer Segmentation")
    st.image("assets/logo.png")

file = st.file_uploader("Upload Dataset", type=["csv", "xlsx"])

if file is None:
    st.info("Upload a CSV or Excel dataset to get started.")
    st.stop()

ext = file.name.rsplit(".", 1)[-1].lower()
if ext == "csv":
    df = pd.read_csv(file, index_col=0)
elif ext == "xlsx":
    df = pd.read_excel(file, index_col=0)
else:
    st.error("Unsupported file type. Please upload a CSV or Excel file.")
    st.stop()

columns = st.multiselect("Select Columns for Segmentation", options=df.columns)
if len(columns) < 2:
    st.info("Select at least two columns for segmentation.")
    st.stop()

df = df[columns]
model_data = pd.get_dummies(df, dtype=int)

scaler = StandardScaler()
scaleed = scaler.fit_transform(model_data)

K = get_optimum_k(model_data)
model = KMeans(n_clusters=K)
model.fit(model_data)
df["label"] = model.labels_


st.subheader("Customer Segmentation")
st.scatter_chart(x=columns[0], y=columns[1], color="label", data=df)


#  model = DBSCAN(eps=0.02, min_samples=5)
# model.fit(scaled)
