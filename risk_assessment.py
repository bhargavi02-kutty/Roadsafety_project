
import streamlit as st

def show_risk_predictor():

    st.title("🧭 Smart Road Risk Predictor")

    st.write("""
    Enter your current road conditions to estimate
    the possible risk level and receive safety recommendations.
    """)

    st.subheader("1. Select Road Conditions")

    col1, col2 = st.columns(2)

    with col1:

        weather = st.selectbox(
            "🌦️ Weather Condition",
            ["Sunny", "Rainy", "Foggy"]
        )

        time = st.selectbox(
            "🕒 Travel Time",
            ["Day", "Night"]
        )

        traffic = st.selectbox(
            "🚗 Traffic Density",
            ["Low", "Medium", "Heavy"]
        )

    with col2:

        road = st.selectbox(
            "🛣️ Road Condition",
            ["Good", "Damaged", "Slippery"]
        )

        user = st.selectbox(
            "👤 Select User Type",
            ["Two-wheeler Rider", "Pedestrian"]
        )

    st.divider()

    if st.button("🔍 Predict Road Risk", use_container_width=True):

        score = 0

        # Weather risk
        if weather == "Rainy":
            score += 18
        elif weather == "Foggy":
            score += 24

        # Time risk
        if time == "Night":
            score += 12

        # Traffic risk
        if traffic == "Medium":
            score += 12
        elif traffic == "Heavy":
            score += 22

        # Road condition risk
        if road == "Damaged":
            score += 18
        elif road == "Slippery":
            score += 25

        # Additional risk based on user type
        if user == "Pedestrian" and traffic == "Heavy":
            score += 8

        if user == "Pedestrian" and time == "Night":
            score += 5

        if user == "Two-wheeler Rider" and road in ["Damaged", "Slippery"]:
            score += 5

        if user == "Two-wheeler Rider" and weather in ["Rainy", "Foggy"]:
            score += 4

        # Maximum score
        score = min(score, 100)

        # Determine risk level
        if score < 30:
            level = "LOW"
            color = "success"

        elif score < 60:
            level = "MEDIUM"
            color = "warning"

        else:
            level = "HIGH"
            color = "error"

        st.subheader("2. Road Risk Assessment")

        st.metric("Road Risk Score", f"{score}/100")

        st.progress(score / 100)

        if level == "LOW":
            st.success("🟢 LOW RISK - Conditions are relatively favourable.")

        elif level == "MEDIUM":
            st.warning("🟠 MEDIUM RISK - Take extra precautions.")

        else:
            st.error("🔴 HIGH RISK - Consider delaying your journey or choosing a safer route.")

        # Personalized recommendations
        st.subheader("3. Safety Recommendations")

        recommendations = []

        if weather == "Rainy":
            recommendations.append(
                "Rainy weather: Reduce speed and maintain a safe distance."
            )

        if weather == "Foggy":
            recommendations.append(
                "Foggy weather: Improve visibility and travel slowly."
            )

        if time == "Night":
            recommendations.append(
                "Night travel: Use well-lit routes and wear reflective clothing."
            )

        if traffic == "Heavy":
            recommendations.append(
                "Heavy traffic: Stay alert and avoid sudden movements."
            )

        if road == "Damaged":
            recommendations.append(
                "Damaged road: Watch for potholes and uneven surfaces."
            )

        if road == "Slippery":
            recommendations.append(
                "Slippery road: Avoid sudden braking and sharp turns."
            )

        if user == "Two-wheeler Rider":
            recommendations.append(
                "Wear a certified helmet and never use a mobile phone while riding."
            )

        else:
            recommendations.append(
                "Use footpaths and designated pedestrian crossings."
            )

        for tip in recommendations:
            st.write("✅ " + tip)

        st.info(
            "This is an educational, rule-based risk estimate. "
            "It is not an official road warning or a guarantee of safety."
        )
