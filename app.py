
import streamlit as st

# Import project modules
from rider_safety import show_rider_safety
from pedestrian_safety import show_pedestrian_safety
from risk_assessment import show_risk_predictor
from helmet_detection import show_helmet_detection
from hazard_reporter import show_hazard_reporter
from emergency import show_emergency
from quiz import show_quiz
from feedback import show_feedback


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="RoadSafe AI",
    page_icon="🚦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #061826, #0b2538, #102f3f);
    color: white;
}

/* Remove top padding */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* General text */
p, label, li {
    color: #ffffff;
}

/* Main title */
.main-title {
    text-align: center;
    font-size: 48px;
    font-weight: 900;
    color: #4ade80;
    text-shadow: 0 0 15px rgba(74, 222, 128, 0.5);
    animation: glow 2s infinite alternate;
}

@keyframes glow {
    from {
        text-shadow: 0 0 8px #22c55e;
    }
    to {
        text-shadow: 0 0 25px #4ade80;
    }
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #d1fae5;
    font-size: 19px;
    margin-bottom: 25px;
}

/* Animated road line */
.road-line {
    width: 100%;
    height: 5px;
    background: repeating-linear-gradient(
        to right,
        #facc15 0px,
        #facc15 45px,
        transparent 45px,
        transparent 85px
    );
    animation: roadmove 2s linear infinite;
    margin: 20px 0;
}

@keyframes roadmove {
    from {
        background-position: 0;
    }
    to {
        background-position: 85px;
    }
}

/* Feature cards */
.feature-card {
    background: #dcfce7 !important;
    border: 2px solid #4ade80;
    border-radius: 15px;
    padding: 22px 12px;
    text-align: center;
    color: #14532d !important;
    font-size: 16px;
    font-weight: bold;
    min-height: 85px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
    transition: all 0.3s ease;
}

.feature-card span {
    color: #14532d !important;
}

.feature-card:hover {
    background: #bbf7d0 !important;
    border-color: #22c55e;
    transform: translateY(-7px);
    box-shadow: 0 0 18px rgba(74, 222, 128, 0.4);
}

/* Feature icons */
.feature-icon {
    font-size: 25px;
}

/* Section heading */
.section-heading {
    color: #4ade80;
    font-size: 25px;
    font-weight: bold;
    margin-top: 20px;
    margin-bottom: 15px;
}

/* Dashboard metric cards */
div[data-testid="stMetric"] {
    background: #102a43;
    border: 1px solid #0891b2;
    padding: 15px;
    border-radius: 12px;
}

div[data-testid="stMetric"] label {
    color: #bae6fd !important;
}

div[data-testid="stMetricValue"] {
    color: #4ade80 !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #071c2c, #123047);
}

section[data-testid="stSidebar"] * {
    color: white;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #16a34a, #059669);
    color: white !important;
    border: none;
    border-radius: 10px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton > button:hover {
    background: #22c55e;
    transform: scale(1.03);
    box-shadow: 0 0 12px #22c55e;
}

/* Inputs */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background-color: #f0fdf4 !important;
    color: #14532d !important;
}

/* Select boxes */
.stSelectbox div[data-baseweb="select"] {
    background-color: #f0fdf4;
    color: #14532d;
}

/* Safety banner */
.safety-banner {
    background: linear-gradient(90deg, #14532d, #166534);
    border: 1px solid #4ade80;
    border-radius: 15px;
    padding: 20px;
    text-align: center;
    color: white !important;
    font-size: 18px;
    font-weight: bold;
    margin-top: 25px;
}

/* Traffic signal */
.traffic-signal {
    display: flex;
    justify-content: center;
    gap: 12px;
    margin: 20px;
}

.signal {
    width: 22px;
    height: 22px;
    border-radius: 50%;
    animation: pulse 1.5s infinite alternate;
}

.red {
    background: #ef4444;
    box-shadow: 0 0 15px #ef4444;
}

.yellow {
    background: #facc15;
    box-shadow: 0 0 15px #facc15;
}

.green {
    background: #22c55e;
    box-shadow: 0 0 15px #22c55e;
}

@keyframes pulse {
    from {
        opacity: 0.5;
    }
    to {
        opacity: 1;
    }
}

/* Hide Streamlit footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.markdown(
    "<h1 style='color:#4ade80;text-align:center;'>🚦 RoadSafe AI</h1>",
    unsafe_allow_html=True
)

st.sidebar.markdown(
    "<p style='text-align:center;color:#d1fae5;'>Your Smart Road Safety Companion</p>",
    unsafe_allow_html=True
)

st.sidebar.markdown("---")

menu = st.sidebar.radio(
    "📌 Navigation",
    [
        "🏠 Home",
        "🏍️ Rider Safety",
        "🚶 Pedestrian Safety",
        "🔍 Smart Road Risk Predictor",
        "🪖 Helmet Detection",
        "⚠️ Road Hazard Reporter",
        "🚨 Emergency SOS",
        "📝 Safety Quiz",
        "💬 Feedback"
    ]
)

st.sidebar.markdown("---")

st.sidebar.markdown(
    """
    <div style='text-align:center;'>
        <h3 style='color:#4ade80;'>Stay Safe!</h3>
        <p>Follow traffic rules.<br>Protect every life.</p>
        <p style='font-size:28px;'>🚦 🛵 🚶</p>
    </div>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

if menu == "🏠 Home":

    st.markdown(
        "<div class='main-title'>🚦 RoadSafe AI</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<div class='subtitle'>Protecting Two-Wheeler Riders and Pedestrians</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<div class='road-line'></div>",
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class='traffic-signal'>
            <div class='signal red'></div>
            <div class='signal yellow'></div>
            <div class='signal green'></div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        "<h2 style='color:#4ade80;'>Welcome to RoadSafe AI! 👋</h2>",
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <p style='font-size:17px;color:#e0f2fe;'>
        RoadSafe AI is a smart road safety awareness application designed
        to help two-wheeler riders and pedestrians understand road risks,
        follow traffic rules and improve their safety.
        </p>
        """,
        unsafe_allow_html=True
    )

    # Dashboard metrics
    st.markdown(
        "<h3 class='section-heading'>📊 Safety Dashboard</h3>",
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Safety Features", "8", "Explore")

    with col2:
        st.metric("Target Users", "2", "Riders & Pedestrians")

    with col3:
        st.metric("Safety Awareness", "100%", "Learn & Practice")

    # Features
    st.markdown(
        "<h3 class='section-heading'>✨ Explore Our Features</h3>",
        unsafe_allow_html=True
    )

    feature_data = [
        ("🏍️", "Two-Wheeler Rider Safety"),
        ("🚶", "Pedestrian Safety"),
        ("🔍", "Smart Road Risk Predictor"),
        ("🪖", "Helmet Detection"),
        ("⚠️", "Road Hazard Reporter"),
        ("🚨", "Emergency SOS"),
        ("📝", "Safety Quiz"),
        ("💬", "User Feedback")
    ]

    for i in range(0, len(feature_data), 2):

        col1, col2 = st.columns(2)

        for col, feature in zip(
            [col1, col2],
            feature_data[i:i + 2]
        ):

            with col:
                icon, name = feature

                st.markdown(
                    f"""
                    <div class='feature-card'>
                        <span class='feature-icon'>{icon}</span>
                        <span>{name}</span>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    # Safety banner
    st.markdown(
        """
        <div class='safety-banner'>
            🛑 Road Safety is Everyone's Responsibility!<br>
            <span style='font-size:15px;'>
            Wear a helmet • Follow traffic rules • Stay alert
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown(
        "<p style='text-align:center;color:#bae6fd;'>"
        "Made with ❤️ using Python and Streamlit"
        "</p>",
        unsafe_allow_html=True
    )


# --------------------------------------------------
# RIDER SAFETY
# --------------------------------------------------

elif menu == "🏍️ Rider Safety":
    show_rider_safety()


# --------------------------------------------------
# PEDESTRIAN SAFETY
# --------------------------------------------------

elif menu == "🚶 Pedestrian Safety":
    show_pedestrian_safety()


# --------------------------------------------------
# SMART ROAD RISK PREDICTOR
# --------------------------------------------------

elif menu == "🔍 Smart Road Risk Predictor":
    show_risk_predictor()


# --------------------------------------------------
# HELMET DETECTION
# --------------------------------------------------

elif menu == "🪖 Helmet Detection":
    show_helmet_detection()


# --------------------------------------------------
# ROAD HAZARD REPORTER
# --------------------------------------------------

elif menu == "⚠️ Road Hazard Reporter":
    show_hazard_reporter()


# --------------------------------------------------
# EMERGENCY SOS
# --------------------------------------------------

elif menu == "🚨 Emergency SOS":
    show_emergency()


# --------------------------------------------------
# SAFETY QUIZ
# --------------------------------------------------

elif menu == "📝 Safety Quiz":
    show_quiz()


# --------------------------------------------------
# FEEDBACK
# --------------------------------------------------

elif menu == "💬 Feedback":
    show_feedback()
