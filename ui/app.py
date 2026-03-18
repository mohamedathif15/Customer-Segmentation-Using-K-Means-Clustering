import streamlit as st
import pandas as pd
from sklearn.cluster import KMeans

st.title("Customer Segmentation App")

data = pd.read_csv("notebook/data/Mall_Customers.csv")

x = data.iloc[:, [3,4]].values

kmeans = KMeans(n_clusters=5)
y = kmeans.fit_predict(x)

data['Cluster'] = y

st.write(data.head())