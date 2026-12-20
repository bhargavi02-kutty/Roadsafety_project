
import streamlit as st
from PIL import Image
from pathlib import Path

def show_helmet_detection():

    st.title("🪖 AI Helmet Detection System")

    st.write("""
    Upload an image of a two-wheeler rider to check
    whether a helmet is visible using an optional YOLO model.
    """)

    # Upload image
    st.subheader("1. Upload Rider Image")

    uploaded_file = st.file_uploader(
        "Choose an image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file).convert("RGB")

        st.image(
            image,
            caption="Uploaded Rider Image",
            use_container_width=True
        )

        # YOLO model location
        model_path = Path("models/helmet.pt")

        if model_path.exists():

            try:
                from ultralytics import YOLO

                model = YOLO(str(model_path))

                results = model.predict(
                    image,
                    conf=0.25,
                    verbose=False
                )

                result = results[0]

                # Display detection image
                plotted_image = result.plot()

                st.image(
                    plotted_image[:, :, ::-1],
                    caption="Helmet Detection Results",
                    use_container_width=True
                )

                # Read detected classes
                detected_labels = []

                for box in result.boxes:
                    class_id = int(box.cls[0])
                    label = str(result.names[class_id]).lower()
                    detected_labels.append(label)

                helmet_found = any(
                    "helmet" in label or "hardhat" in label
                    for label in detected_labels
                    if "no_helmet" not in label
                    and "without_helmet" not in label
                )

                no_helmet_found = any(
                    "no_helmet" in label
                    or "without_helmet" in label
                    for label in detected_labels
                )

                if no_helmet_found:
                    st.error("⚠️ No-helmet class detected!")

                elif helmet_found:
                    st.success("✅ Helmet-class object detected!")

                else:
                    st.warning(
                        "No clear helmet detection. "
                        "The result is inconclusive."
                    )

                st.caption(
                    "AI results depend on model accuracy. "
                    "Manual verification is recommended."
                )

            except ImportError:
                st.warning(
                    "Ultralytics is not installed. "
                    "Showing demo mode."
                )

            except Exception as e:
                st.error(f"Detection error: {e}")

        else:

            st.warning(
                "YOLO model not found. "
                "AI detection has not been performed."
            )

            st.info("""
            DEMO MODE

            The uploaded image is displayed, but helmet
            detection is not active.

            To enable actual AI detection:
            1. Install ultralytics.
            2. Obtain a trained helmet detection model.
            3. Place the model inside the models folder.
            4. Rename it to helmet.pt.
            """)

    else:

        st.info("Please upload a rider image to continue.")

    st.divider()

    st.subheader("Helmet Safety Reminder")

    st.success("""
    Always wear a properly fitted and fastened,
    certified helmet while riding a two-wheeler.
    """)
