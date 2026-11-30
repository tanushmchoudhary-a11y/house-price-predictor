
import joblib
import pandas as pd
import streamlit as st

model = joblib.load("model.pkl")

st.title("🏠 House Price Predictor")
st.write("Predicts the median house price of a California neighbourhood.")

inc = st.slider("Median income (in $10,000s)", 0.5, 15.0, 4.0)
age = st.slider("House age (years)", 1, 52, 25)
rooms = st.slider("Average rooms", 1.0, 10.0, 5.0)
beds = st.slider("Average bedrooms", 0.5, 3.0, 1.0)
pop = st.slider("Population", 3, 5000, 1200)
occ = st.slider("Average occupants", 1.0, 6.0, 3.0)
lat = st.slider("Latitude", 32.5, 42.0, 34.0)
lon = st.slider("Longitude", -124.3, -114.3, -118.0)

x = pd.DataFrame(
    [[inc, age, rooms, beds, pop, occ, lat, lon]],
    columns=[
        "MedInc", "HouseAge", "AveRooms", "AveBedrms",
        "Population", "AveOccup", "Latitude", "Longitude"
    ]
)

price = model.predict(x)[0] * 100000

st.metric("Predicted price", f"${price:,.0f}")
