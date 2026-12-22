
import streamlit as st
import pandas as pd
import joblib

# Page Configuration
st.set_page_config(
    page_title="Smart Water AI",
    page_icon="💧",
    layout="wide"
)

# Load AI Model
model = joblib.load("water_shortage_model.pkl")

# Tamil Nadu 38 Districts
districts = [
    "Ariyalur", "Chengalpattu", "Chennai", "Coimbatore",
    "Cuddalore", "Dharmapuri", "Dindigul", "Erode",
    "Kallakurichi", "Kancheepuram", "Kanniyakumari", "Karur",
    "Krishnagiri", "Madurai", "Mayiladuthurai", "Nagapattinam",
    "Namakkal", "Nilgiris", "Perambalur", "Pudukkottai",
    "Ramanathapuram", "Ranipet", "Salem", "Sivaganga",
    "Tenkasi", "Thanjavur", "Theni", "Thoothukudi",
    "Tiruchirappalli", "Tirunelveli", "Tirupathur", "Tiruppur",
    "Tiruvallur", "Tiruvannamalai", "Tiruvarur", "Vellore",
    "Viluppuram", "Virudhunagar"
]

# Sample District Data (Demonstration Only)
district_data = {
    "Coimbatore": [65, 45, 32, 500],
    "Chennai": [40, 20, 35, 800],
    "Tiruppur": [55, 35, 33, 450],
    "Erode": [70, 50, 31, 400],
    "Salem": [60, 40, 32, 420],
    "Madurai": [50, 30, 34, 600]
}

# Login System
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    st.title("💧 Smart Water AI Login")
    st.subheader("Welcome to Smart Water AI")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "1234":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Invalid Username or Password")

    st.stop()

# Dashboard
st.title("💧 Smart Water AI")
st.subheader("AI-Based Water Shortage Prediction System")

st.info(
    "Predict water shortage risk using rainfall, "
    "temperature, water level and daily water usage."
)

if st.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()

st.divider()

# Tamil Nadu Area-wise Monitoring
st.header("📍 Tamil Nadu Area-wise Monitoring")

selected_district = st.selectbox(
    "Select District",
    districts
)

water, rain, temp, usage = district_data.get(
    selected_district, [60, 40, 32, 450]
)

st.success(f"Selected District: {selected_district}")

st.subheader(f"📊 {selected_district} Water Details")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Water Level", f"{water}%")
col2.metric("Rainfall", f"{rain} mm")
col3.metric("Temperature", f"{temp} °C")
col4.metric("Daily Usage", f"{usage} L")

st.caption(
    "Note: District values are sample data for demonstration, "
    "not live district measurements."
)

# District-wise AI Prediction
st.divider()
st.subheader("🤖 District-wise Shortage Prediction")

if st.button("Predict District Water Shortage"):

    district_input = pd.DataFrame([{
        "rainfall": rain,
        "temperature": temp,
        "water_level": water,
        "usage": usage
    }])

    district_prediction = model.predict(district_input)[0]

    if district_prediction == 1:
        st.error(
            f"⚠️ {selected_district}: High Water Shortage Risk"
        )
    else:
        st.success(
            f"✅ {selected_district}: Low Water Shortage Risk"
        )

# District Comparison Chart
st.divider()
st.header("📈 Tamil Nadu District Water Comparison")

comparison_data = pd.DataFrame({
    "District": districts,
    "Water Level (%)": [
        60, 55, 40, 65, 50, 58, 62, 70,
        45, 52, 72, 63, 57, 50, 48, 42,
        61, 75, 59, 56, 44, 53, 60, 51,
        47, 68, 64, 46, 62, 49, 54, 55,
        43, 58, 52, 57, 50, 48
    ]
})

st.bar_chart(
    comparison_data.set_index("District")
)

st.caption(
    "District comparison uses sample values for demonstration only."
)

# Existing Water Shortage Prediction
st.divider()
st.header("💧 Water Shortage Prediction")

col1, col2 = st.columns(2)

with col1:
    rainfall = st.number_input(
        "Rainfall (mm)", min_value=0.0, value=45.0
    )

    temperature = st.number_input(
        "Temperature (°C)", min_value=0.0, value=32.0
    )

with col2:
    water_level = st.slider(
        "Water Level (%)", 0, 100, 65
    )

    usage = st.number_input(
        "Daily Water Usage (Litres)",
        min_value=0.0,
        value=500.0
    )

# Water Monitoring Overview
st.divider()
st.header("📊 Water Monitoring Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("💧 Water Level", f"{water_level}%")
col2.metric("🌧️ Rainfall", f"{rainfall} mm")
col3.metric("🌡️ Temperature", f"{temperature} °C")
col4.metric("🚰 Daily Usage", f"{usage} L")

# AI Prediction
st.divider()
st.header("🤖 AI Water Shortage Prediction")

if st.button("Predict Water Shortage"):

    input_data = pd.DataFrame([{
        "rainfall": rainfall,
        "temperature": temperature,
        "water_level": water_level,
        "usage": usage
    }])

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.error("⚠️ High Water Shortage Risk!")
    else:
        st.success("✅ Low Water Shortage Risk!")

# Water Resource Analysis
st.divider()
st.header("📈 Water Resource Analysis")

chart_data = pd.DataFrame({
    "Water Resources": [
        "Rainfall",
        "Temperature",
        "Water Level",
        "Usage"
    ],
    "Values": [
        rainfall,
        temperature,
        water_level,
        usage
    ]
})

st.bar_chart(
    chart_data.set_index("Water Resources")
)

# About Project
st.divider()
st.header("ℹ️ About This Project")

st.write("""
Project Name: Smart Water AI

Technologies:
- Python
- Streamlit
- Pandas
- Random Forest Machine Learning

Purpose:
To predict water shortage risk and support
better water resource management.
""")

st.caption("Smart Water AI - College Project")
