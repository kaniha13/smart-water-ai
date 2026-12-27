
import streamlit as st
import pandas as pd
import joblib
import requests
# Professional Dashboard Design
st.markdown("""
<style>
.stApp {
    background-color: #F4F8FC;
}

.main-header {
    background: linear-gradient(90deg, #075985, #0284C7);
    padding: 25px;
    border-radius: 15px;
    color: white;
    text-align: center;
    margin-bottom: 25px;
}

div[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #DCE7F1;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}

.stButton > button {
    background-color: #0284C7;
    color: white;
    border-radius: 8px;
    border: none;
}
</style>
""", unsafe_allow_html=True)
def get_weather(district):
    # Find district location
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    geo_params = {
        "name": district,
        "count": 1,
        "countryCode": "IN",
        "language": "en",
        "format": "json"
    }

    geo_response = requests.get(geo_url, params=geo_params)
    geo_data = geo_response.json()

    if not geo_data.get("results"):
        raise ValueError("District location not found")

    latitude = geo_data["results"][0]["latitude"]
    longitude = geo_data["results"][0]["longitude"]

    # Get live weather
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,precipitation,rain",
        "timezone": "Asia/Kolkata"
    }

    response = requests.get(url, params=params)
    data = response.json()

    return data["current"]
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

st.markdown("""
<div class="main-header">
    <h1>💧 Smart Water AI</h1>
    <h3>AI-Based Water Shortage Prediction System</h3>
    <p>Smart Monitoring | Live Weather | AI Prediction</p>
</div>
""", unsafe_allow_html=True)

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
st.subheader(f"🌦️ Live Weather – {selected_district}")

try:
    weather = get_weather(selected_district)

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Temperature",
        f"{weather['temperature_2m']} °C"
    )

    col2.metric(
        "Humidity",
        f"{weather['relative_humidity_2m']} %"
    )

    col3.metric(
        "Rain",
        f"{weather['rain']} mm"
    )

except Exception:
    st.warning("Live weather data is currently unavailable.")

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
st.markdown("""
<div style="
    background-color:#E0F2FE;
    padding:15px;
    border-radius:12px;
    border-left:5px solid #0284C7;">
    <h2 style="color:#075985;">📈 Tamil Nadu District Water Comparison</h2>
    <p style="color:#334155;">Compare water-level indicators across 38 districts.</p>
</div>
""", unsafe_allow_html=True)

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

st.markdown("""
<h2 style="color:#075985;">📊 Water Monitoring Overview</h2>
<p style="color:#64748B;">Current water resource indicators</p>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("💧 Water Level", f"{water_level}%")

with col2:
    st.metric("🌧️ Rainfall", f"{rainfall} mm")

with col3:
    st.metric("🌡️ Temperature", f"{temperature} °C")

with col4:
    st.metric("🚰 Daily Usage", f"{usage} L")
# AI Prediction
st.divider()
st.markdown("""
<div style="
    background-color:#E0F2FE;
    padding:15px;
    border-radius:12px;
    border-left:5px solid #0284C7;">
    <h2 style="color:#075985;">🤖 AI Water Shortage Prediction</h2>
    <p style="color:#334155;">Predict water shortage risk using AI-powered analysis.</p>
</div>
""", unsafe_allow_html=True)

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
# AI Water Saving Suggestions
st.divider()
st.markdown("""
<div style="
    background-color:#E0F2FE;
    padding:15px;
    border-radius:12px;
    border-left:5px solid #0284C7;">
    <h3 style="color:#075985;">🌱 AI Water Saving Suggestions</h3>
    <p style="color:#334155;">Smart recommendations to reduce water wastage.</p>
</div>
""", unsafe_allow_html=True)
st.header("🌱 AI Water Saving Suggestions")

st.write("Personalized water conservation tips based on your inputs.")

if water_level < 40:
    st.warning("⚠️ Water level is low!")
    st.write("- Reduce unnecessary water usage.")
    st.write("- Reuse household water for gardening.")
    st.write("- Check taps and pipes for leakage.")

elif rainfall < 30:
    st.warning("🌧️ Rainfall is low!")
    st.write("- Collect and store rainwater.")
    st.write("- Avoid unnecessary water wastage.")
    st.write("- Use water-saving methods for gardening.")

elif usage > 600:
    st.warning("🚰 Daily water usage is high!")
    st.write("- Reduce daily water consumption.")
    st.write("- Use buckets instead of long showers.")
    st.write("- Repair leaking taps.")

else:
    st.success("✅ Your water usage is within the selected limits.")
    st.write("- Continue saving water.")
    st.write("- Monitor your daily water usage.")
    st.write("- Collect rainwater whenever possible.")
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
