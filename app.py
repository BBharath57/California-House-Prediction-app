import streamlit as st
import joblib
import numpy as np
import pandas as pd

# Load model
model = joblib.load("model.pkl")

st.set_page_config(page_title="California Housing Price Predictor", page_icon="🏠", layout="centered")

st.title("🏠 California Housing Price Predictor")
st.write("""
Predict the **median house value** in a California district  
based on features from the **1990 U.S. Census**.
""")

# --- Input section ---
st.header("📋 Enter Block Group Information:")

col1, col2 = st.columns(2)
with col1:
    MedInc = st.slider("Median Income (in $10,000s)", 1, 15, 5)  # integer step
    HouseAge = st.slider("Median House Age (years)", 1, 52, 25, step=1)
    AveRooms = st.slider("Average Rooms per Household", 1, 10, 5, step=1)
    AveBedrms = st.slider("Average Bedrooms per Household", 1, 5, 1, step=1)

with col2:
    Population = st.slider("Population (total people)", 100, 5000, 1500, step=50)
    AveOccup = st.slider("Average Occupancy (people per household)", 1, 6, 3, step=1)
    Latitude = st.slider("Latitude", 32, 42, 37, step=1)
    Longitude = st.slider("Longitude", -124, -114, -120, step=1)

# --- Show location on map ---
st.subheader("📍 Selected Location on Map")
map_data = pd.DataFrame({'lat': [Latitude], 'lon': [Longitude]})
st.map(map_data, zoom=6, use_container_width=True)

# --- Prediction section ---
if st.button("🔮 Predict House Price"):
    # Convert all slider values to float for model compatibility
    features = np.array([[float(MedInc), float(HouseAge), float(AveRooms),
                          float(AveBedrms), float(Population),
                          float(AveOccup), float(Latitude), float(Longitude)]])

    prediction = model.predict(features)
    predicted_price = round(prediction[0] * 100000, 2)  # convert to dollars

    st.subheader("🏡 Predicted Median House Value:")
    st.success(f"${predicted_price:,.0f}")
    st.caption("*(Predicted using tuned XGBoost Regressor — trained on 1990 California census data)*")

# --- Footer ---
st.markdown("""
---
🧠 **Feature Descriptions:**
- **Median Income:** Median household income (×$10,000)  
- **House Age:** Median age of houses in years  
- **Average Rooms / Bedrooms:** Average per household  
- **Population:** Total people in the block group  
- **Average Occupancy:** People per household  
- **Latitude & Longitude:** Geographic coordinates (California)

💡 *All values are based on 1990 U.S. Census data and represent block group averages.*

   *predictions can vary $12K–$18K*
""")
