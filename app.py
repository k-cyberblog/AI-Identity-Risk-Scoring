import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="AI Access Control", layout="wide")

st.title("AI-Driven Identity Risk Scoring System")

st.write("Real-time login monitoring with user behavior tracking and analytics dashboard.")

# Initialize storage
if "logs" not in st.session_state:
    st.session_state.logs = []

if "user_profiles" not in st.session_state:
    st.session_state.user_profiles = {}

users = ["U101", "U102", "U103"]
locations = ["India", "USA", "Germany", "Singapore"]
devices = ["Laptop", "Mobile", "Tablet"]
resources = ["Dashboard", "Email", "Admin Panel"]

if st.button("Generate Login Attempt"):

    user = random.choice(users)
    location = random.choice(locations)
    device = random.choice(devices)
    resource = random.choice(resources)
    hour = random.randint(0, 23)

    odd_time = hour < 6 or hour > 22

    # Get user behavior profile
    profile = st.session_state.user_profiles.get(user, {
        "locations": [],
        "devices": []
    })

    new_location = location not in profile["locations"]
    new_device = device not in profile["devices"]

    risk_score = 0
    reasons = []

    if new_device:
        risk_score += 2
        reasons.append("New Device")

    if new_location:
        risk_score += 3
        reasons.append("Unusual Location")

    if odd_time:
        risk_score += 1
        reasons.append("Odd Login Time")

    if resource == "Admin Panel":
        risk_score += 2
        reasons.append("Sensitive Resource")

    # Decision logic
    if risk_score <= 2:
        decision = "ALLOW"
        color = "green"
    elif risk_score <= 5:
        decision = "MFA REQUIRED"
        color = "orange"
    else:
        decision = "BLOCK"
        color = "red"

    # Update user profile
    profile["locations"].append(location)
    profile["devices"].append(device)
    st.session_state.user_profiles[user] = profile

    log = {
        "User": user,
        "Location": location,
        "Device": device,
        "Hour": hour,
        "Resource": resource,
        "Risk Score": risk_score,
        "Decision": decision
    }

    st.session_state.logs.append(log)

    # Display current login
    st.subheader("Current Login")
    st.write(log)

    st.subheader("⚠ Risk Factors")
    st.write(reasons if reasons else ["Normal Behavior"])

    st.subheader("Decision")
    st.markdown(f"<h2 style='color:{color};'>{decision}</h2>", unsafe_allow_html=True)

# -------------------------
# ANALYTICS DASHBOARD
# -------------------------

st.subheader("Analytics Dashboard")

if st.session_state.logs:

    df = pd.DataFrame(st.session_state.logs)

    col1, col2 = st.columns(2)

    with col1:
        st.write("### Risk Score Distribution")
        st.bar_chart(df["Risk Score"])

    with col2:
        st.write("### Decision Breakdown")
        decision_counts = df["Decision"].value_counts()
        st.bar_chart(decision_counts)

    st.write("### Login History")
    st.dataframe(df)

else:
    st.write("No data yet. Generate login attempts.")