
import streamlit as st
import pandas as pd
import os
from datetime import datetime

def show_feedback():

    st.title("💬 User Feedback")
    st.write("Share your experience and help us improve RoadSafe AI.")

    st.subheader("📝 Submit Your Feedback")

    with st.form("feedback_form"):

        name = st.text_input("Your Name (Optional)")

        rating = st.select_slider(
            "How would you rate this application?",
            options=[1, 2, 3, 4, 5],
            value=5
        )

        category = st.selectbox(
            "Feedback Category",
            [
                "Application Design",
                "Road Safety Information",
                "Risk Predictor",
                "Helmet Detection",
                "Hazard Reporter",
                "Other"
            ]
        )

        comments = st.text_area(
            "Write your feedback or suggestions"
        )

        submitted = st.form_submit_button("Submit Feedback")

        if submitted:

            if comments.strip() == "":
                st.warning("Please enter your feedback.")

            else:

                feedback = {
                    "Name": name,
                    "Rating": rating,
                    "Category": category,
                    "Comments": comments,
                    "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }

                os.makedirs("data", exist_ok=True)

                file_path = "data/feedback.csv"

                new_feedback = pd.DataFrame([feedback])

                if os.path.exists(file_path):
                    new_feedback.to_csv(
                        file_path,
                        mode="a",
                        header=False,
                        index=False
                    )
                else:
                    new_feedback.to_csv(
                        file_path,
                        index=False
                    )

                st.success("✅ Thank you! Your feedback has been submitted.")

    st.divider()

    st.subheader("⭐ About RoadSafe AI")

    st.write(
        """
        RoadSafe AI is an educational road safety application
        designed to create awareness among two-wheeler riders
        and pedestrians.

        Our goal is to encourage safer roads through:
        - Rider safety awareness
        - Pedestrian safety guidelines
        - Road risk prediction
        - Helmet detection demonstration
        - Road hazard reporting
        - Emergency information
        - Interactive safety quizzes
        """
    )
