
import streamlit as st

def show_pedestrian_safety():

    st.title("🚶 Pedestrian Safety")

    st.write("""
    Pedestrian safety helps people walk and cross roads
    safely while avoiding accidents.
    """)

    # 1. Road Crossing
    st.header("🚸 1. Safe Road Crossing")

    st.write("""
    Follow these rules before crossing a road:

    - Always use zebra crossings.
    - Look right, left and right again.
    - Wait until vehicles stop or there is a safe gap.
    - Never run while crossing.
    - Avoid crossing between parked vehicles.
    """)

    st.success("Always use designated pedestrian crossings whenever available.")

    # 2. Traffic Signals
    st.header("🚦 2. Traffic Signal Awareness")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.success("🟢 GREEN")
        st.write("Cross only when the pedestrian signal allows it and the road is clear.")

    with col2:
        st.warning("🟡 YELLOW")
        st.write("Wait and be alert. Do not start crossing.")

    with col3:
        st.error("🔴 RED")
        st.write("Stop and wait before crossing.")

    # 3. Footpath Safety
    st.header("🚶 3. Footpath Safety")

    st.write("""
    - Always walk on the footpath.
    - Avoid walking on busy roads.
    - Keep away from moving vehicles.
    - Do not block other pedestrians.
    - Be careful near parking areas and junctions.
    """)

    # 4. Night Safety
    st.header("🌙 4. Nighttime Walking Safety")

    st.write("""
    - Wear light-coloured or reflective clothing.
    - Walk on well-lit roads.
    - Avoid isolated routes where possible.
    - Stay alert near vehicles.
    - Avoid using mobile phones while crossing roads.
    """)

    # 5. Pedestrian Safety Checklist
    st.header("✅ 5. Pedestrian Safety Checklist")

    checklist = [
        "I use footpaths whenever available.",
        "I use zebra crossings to cross roads.",
        "I follow pedestrian traffic signals.",
        "I look both ways before crossing.",
        "I avoid mobile phone distractions.",
        "I wear visible clothing at night."
    ]

    completed = 0

    for item in checklist:
        if st.checkbox(item, key="pedestrian_" + item):
            completed += 1

    total = len(checklist)

    st.progress(completed / total)

    st.write(f"Completed: {completed}/{total} safety checks")

    if completed == total:
        st.success("Excellent! You follow all the listed safety practices.")
    else:
        st.warning("Review the remaining safety practices.")

    # 6. Safety Reminder
    st.header("💡 Important Safety Reminder")

    st.info("""
    Never assume that drivers have noticed you.

    Stay alert, use designated crossings,
    and make yourself visible to other road users.
    """)

