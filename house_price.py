import streamlit as st
import pandas as pd
import numpy as np
import joblib

# Load model & scaler
model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")

st.set_page_config(page_title="🏠 House Price Predictor", layout="centered")
st.title("🏠 House Price Predictor")
st.write("Enter house details to predict price quickly")

# User Inputs
longitude = st.number_input("Longitude = East-West Position", format="%.6f")
latitude = st.number_input("Latitude  = North-South Position", format="%.6f")
age = st.number_input("Housing Median Age", min_value=1)
rooms = st.number_input("Total Rooms", min_value=1)
bedrooms = st.number_input("Total Bedrooms", min_value=1)
population = st.number_input("Population", min_value=1)
households = st.number_input("Households", min_value=1)
income = st.number_input("Median Income", min_value=0.0, format="%.2f")

ocean = st.selectbox("Ocean Proximity", ["Select", "<1H OCEAN", "INLAND", "ISLAND", "NEAR BAY", "NEAR OCEAN"])

# Predict
if st.button("Predict Price"):
    if ocean == "Select":
        st.warning("⚠️ Select valid Ocean Proximity")
    elif rooms <= 0 or bedrooms <= 0 or households <= 0:
        st.warning("⚠️ Enter valid non-zero values for Rooms, Bedrooms, and Households")
    else:
        # Feature Engineering
        bedroom_ratio = bedrooms / rooms
        household_rooms = rooms / households

        # One-Hot Encoding for Ocean Proximity
        ocean_features = [0]*5
        ocean_map = {"<1H OCEAN":0,"INLAND":1,"ISLAND":2,"NEAR BAY":3,"NEAR OCEAN":4}
        ocean_features[ocean_map[ocean]] = 1

        # Input array
        data = np.array([[longitude, latitude, age, rooms, bedrooms, population,
                          households, income, *ocean_features, bedroom_ratio, household_rooms]])

        # Scale and predict
        data_scaled = scaler.transform(data)
        price = model.predict(data_scaled)[0]

        st.success(f"🏠 Estimated House Price: ${price:,.0f}")