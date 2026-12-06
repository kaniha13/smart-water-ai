import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Smart Water AI",
    page_icon="💧",
    layout="wide"
)
model = joblib.load("water_shortage_model.pkl")

# Login system
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.title("💧 Smart Water AI Login")

    username = st.text_input("Enter Username")
    password = st.text_input("Enter Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "1234":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Invalid Username or Password")

    st.stop()

# Dashboard
st.title("💧 Smart Water AI")
st.subheader("AI-Based Water Shortage Prediction Dashboard")

st.info("""
This project uses Machine Learning to predict water shortage risk
based on rainfall, temperature, water level and daily water usage.
""")

if st.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()

st.divider()

# Input details
st.header("Water Shortage Prediction")

col1, col2 = st.columns(2)

with col1:
    rainfall = st.number_input("Rainfall (mm)", min_value=0.0, value=45.0)
    temperature = st.number_input("Temperature (°C)", min_value=0.0, value=32.0)

with col2:
    water_level = st.slider("Water Level (%)", 0, 100, 65)
    usage = st.number_input("Daily Water Usage", min_value=0.0, value=500.0)

if st.button("Predict Water Shortage"):
    input_data = pd.DataFrame([{
        "rainfall": rainfall,
        "temperature": temperature,
        "water_level": water_level,
        "usage": usage
    }])

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.error("High Water Shortage Risk!")
    else:
        st.success("Low Water Shortage Risk!")

# Chart
st.divider()
st.header("📊 Water Resource Details")

chart_data = pd.DataFrame({
    "Water Resources": ["Rainfall", "Temperature", "Water Level", "Usage"],
    "Values": [rainfall, temperature, water_level, usage]
})

st.bar_chart(chart_data.set_index("Water Resources"))

# About
st.divider()
st.header("ℹ️ About This Project")

st.write("""
**Project Name:** AI-Based Smart Water Shortage Prediction System

**Technology Used:**
- Python
- Streamlit
- Pandas
- Random Forest Algorithm

**Purpose:** To predict water shortage risk using water resource details.
""")

st.caption("Educational prototype using a small synthetic dataset.")