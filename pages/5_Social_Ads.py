import streamlit as st
import numpy as np
import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier

# Title
st.title("🧠 Social Network Ads Purchase Prediction")

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv("pages/Social_Network_Ads.csv")

data = load_data()

st.subheader("Dataset Preview")
st.write(data.head())

# Features
X = data.iloc[:, [2, 3]].values
y = data.iloc[:, 4].values

# Train model (or load if exists)
@st.cache_resource
def train_model():
    sc = StandardScaler()
    X_scaled = sc.fit_transform(X)

    model = RandomForestClassifier(n_estimators=10, random_state=0)
    model.fit(X_scaled, y)

    return model, sc

model, scaler = train_model()

# Sidebar input
st.sidebar.header("Enter User Details")

age = st.sidebar.slider("Age", 18, 60, 30)
salary = st.sidebar.slider("Estimated Salary", 15000, 150000, 50000)

# Predict button
if st.sidebar.button("Predict"):
    input_data = np.array([[age, salary]])
    input_scaled = scaler.transform(input_data)

    prediction = model.predict(input_scaled)

    if prediction[0] == 1:
        st.success("✅ User is likely to PURCHASE")
    else:
        st.error("❌ User is NOT likely to purchase")

# Visualization
st.subheader("Age vs Salary Distribution")

st.scatter_chart(
    data=data,
    x="Age",
    y="EstimatedSalary",
    color="Purchased"
)