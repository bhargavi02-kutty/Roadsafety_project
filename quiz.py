
import streamlit as st

def show_quiz():

    st.title("📝 Road Safety Quiz")
    st.write("Test your knowledge about road safety!")

    questions = [
        {
            "question": "1. What should a two-wheeler rider wear?",
            "options": [
                "Cap",
                "Helmet",
                "Sunglasses",
                "Scarf"
            ],
            "answer": "Helmet"
        },
        {
            "question": "2. What does a red traffic light mean?",
            "options": [
                "Go",
                "Stop",
                "Turn left",
                "Speed up"
            ],
            "answer": "Stop"
        },
        {
            "question": "3. Where should pedestrians walk?",
            "options": [
                "On the footpath",
                "In the middle of the road",
                "On the divider",
                "Anywhere"
            ],
            "answer": "On the footpath"
        },
        {
            "question": "4. What should you do before crossing a road?",
            "options": [
                "Run immediately",
                "Use your phone",
                "Look both ways",
                "Close your eyes"
            ],
            "answer": "Look both ways"
        },
        {
            "question": "5. What is the emergency number in India?",
            "options": [
                "1000",
                "112",
                "555",
                "200"
            ],
            "answer": "112"
        },
        {
            "question": "6. Is using a mobile phone while driving safe?",
            "options": [
                "Yes",
                "No"
            ],
            "answer": "No"
        },
        {
            "question": "7. What should you do during heavy rain?",
            "options": [
                "Drive faster",
                "Maintain a safe distance and reduce speed",
                "Ignore road conditions",
                "Use high speed"
            ],
            "answer": "Maintain a safe distance and reduce speed"
        },
        {
            "question": "8. What should pedestrians use to cross a busy road?",
            "options": [
                "Zebra crossing",
                "Road divider",
                "Vehicle lane",
                "Parking area"
            ],
            "answer": "Zebra crossing"
        }
    ]

    st.subheader("Answer All Questions")

    with st.form("road_safety_quiz"):

        user_answers = []

        for i, q in enumerate(questions):

            st.write(f"**{q['question']}**")

            answer = st.radio(
                "Choose your answer:",
                q["options"],
                key=f"question_{i}"
            )

            user_answers.append(answer)

        submitted = st.form_submit_button("Submit Quiz")

    if submitted:

        score = 0

        st.divider()
        st.subheader("📊 Your Quiz Results")

        for i, q in enumerate(questions):

            if user_answers[i] == q["answer"]:
                score += 1
                st.success(f"Question {i + 1}: Correct!")
            else:
                st.error(
                    f"Question {i + 1}: Incorrect. "
                    f"Correct answer: {q['answer']}"
                )

        percentage = (score / len(questions)) * 100

        st.metric("Your Score", f"{score}/{len(questions)}")
        st.progress(int(percentage))

        st.write(f"**Awareness Score: {percentage:.0f}%**")

        if percentage >= 80:
            st.success("🏆 Excellent! You have good road safety awareness.")
        elif percentage >= 50:
            st.warning("👍 Good effort! Revise a few road safety rules.")
        else:
            st.error("📚 Keep learning! Practice road safety rules regularly.")

        st.info(
            "Remember: Following road safety rules can help protect "
            "riders, pedestrians, and other road users."
        )
