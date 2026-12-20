
import streamlit as st

def show_emergency():

    st.title("🚨 Emergency SOS")
    st.write("Important emergency information for road accidents and unsafe situations.")

    st.error(
        "If someone is seriously injured, call emergency services immediately. "
        "Do not depend on this application for emergency assistance."
    )

    st.subheader("📞 Emergency Contact Numbers")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Emergency Helpline", "112")
        st.caption("National emergency response number")

    with col2:
        st.metric("Ambulance", "108")
        st.caption("Ambulance service in many Indian states")

    st.markdown("---")

    st.subheader("🆘 What to Do During a Road Accident")

    steps = [
        "Stay calm and move to a safe place if possible.",
        "Call 112 for emergency assistance.",
        "Request an ambulance if anyone is injured.",
        "Avoid moving a seriously injured person unless there is immediate danger.",
        "Share the accident location with emergency responders.",
        "Do not crowd around the accident scene."
    ]

    for i, step in enumerate(steps, start=1):
        st.write(f"**{i}.** {step}")

    st.markdown("---")

    st.subheader("🏥 Find a Nearby Hospital")

    st.write(
        "Use Google Maps to search for hospitals near your current location."
    )

    st.link_button(
        "🔍 Search Nearby Hospitals",
        "https://www.google.com/maps/search/hospitals+near+me"
    )

    st.markdown("---")

    st.subheader("📍 Emergency Safety Tips")

    st.info(
        """
        - Keep emergency contact numbers saved on your phone.
        - Wear a helmet while riding a two-wheeler.
        - Keep your phone charged.
        - Share your location with trusted contacts when necessary.
        - Follow instructions from emergency responders.
        """
    )

    st.caption(
        "RoadSafe AI provides emergency information for awareness only. "
        "It does not contact emergency services automatically."
    )
