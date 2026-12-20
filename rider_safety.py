
import streamlit as st

def show_rider_safety():

    st.title("🏍️ Two-Wheeler Rider Safety")

    st.write(
        "Learn important safety practices to prevent "
        "two-wheeler accidents and protect riders."
    )

    # Helmet Safety
    st.header("🪖 1. Helmet Safety")

    st.image(
        "https://images.unsplash.com/photo-1558981806-ec527fa84c39?w=900",
        caption="Two-wheeler safety and protective equipment",
        use_container_width=True
    )

    st.write("""
    - Always wear a certified helmet.
    - Fasten the helmet strap properly.
    - Both rider and pillion passenger should wear helmets.
    - Replace damaged helmets.
    - Never ride without a helmet.
    """)

    st.success(
        "A properly fitted and fastened helmet helps "
        "reduce the risk of serious head injuries."
    )

    # Safe Riding
    st.header("🚦 2. Safe Riding Tips")

    tips = [
        "Follow the speed limits.",
        "Maintain a safe distance from other vehicles.",
        "Follow traffic signals.",
        "Avoid sudden braking and sharp turns.",
        "Never use a mobile phone while riding.",
        "Do not ride under the influence of alcohol.",
        "Use indicators before turning.",
        "Avoid dangerous overtaking."
    ]

    for tip in tips:
        st.write("✅ " + tip)

    # Vehicle Maintenance
    st.header("🔧 3. Vehicle Safety Check")

    st.write("Check your vehicle before starting your journey.")

    checks = [
        "Check tyre pressure and condition",
        "Check front and rear brakes",
        "Check headlights and indicators",
        "Check mirrors",
        "Check horn",
        "Check fuel level",
        "Wear a properly fastened helmet"
    ]

    completed = 0

    for check in checks:
        if st.checkbox(check, key="rider_" + check):
            completed += 1

    total = len(checks)

    st.progress(completed / total)

    st.write(f"Completed: {completed}/{total} checks")

    if completed == total:
        st.success("Great! You completed your pre-ride checklist.")
    else:
        st.warning("Complete the remaining safety checks before riding.")

    # Speed Awareness
    st.header("⚡ 4. Speed Awareness")

    speed = st.slider(
        "Select your riding speed (km/h)",
        min_value=0,
        max_value=120,
        value=40
    )

    st.write(f"Selected speed: {speed} km/h")

    if speed > 80:
        st.error("High speed! Reduce your speed and follow posted limits.")
    elif speed > 50:
        st.warning("Be careful. Check the applicable speed limit.")
    else:
        st.success("Continue riding according to road conditions and posted limits.")

    st.info(
        "Remember: Safe riding protects both you and other road users."
    )
