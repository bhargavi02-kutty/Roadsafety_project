
import streamlit as st
import pandas as pd
import os

def show_hazard_reporter():

    st.title("🚧 Road Hazard Reporter")
    st.write("Report potholes and dangerous road conditions to improve road safety.")

    st.subheader("📝 Submit a New Report")

    with st.form("hazard_form"):

        reporter = st.text_input("Your Name (Optional)")

        hazard_type = st.selectbox(
            "Select Hazard Type",
            [
                "Pothole",
                "Damaged Road",
                "Slippery Road",
                "Open Manhole",
                "Broken Streetlight",
                "Blocked Footpath",
                "Other"
            ]
        )

        location = st.text_input(
            "Location / Nearby Landmark"
        )

        description = st.text_area(
            "Describe the Hazard"
        )

        st.write("📍 GPS Coordinates (Optional)")

        latitude = st.text_input("Latitude")
        longitude = st.text_input("Longitude")

        submit = st.form_submit_button("Submit Report")

        if submit:

            if location.strip() == "":
                st.error("Please enter the hazard location.")

            elif (latitude.strip() == "") != (longitude.strip() == ""):
                st.error("Enter both latitude and longitude, or leave both blank.")

            else:
                try:
                    lat = float(latitude) if latitude.strip() else None
                    lon = float(longitude) if longitude.strip() else None

                    if lat is not None and not (-90 <= lat <= 90):
                        st.error("Latitude must be between -90 and 90.")

                    elif lon is not None and not (-180 <= lon <= 180):
                        st.error("Longitude must be between -180 and 180.")

                    else:
                        report = {
                            "Reporter": reporter,
                            "Hazard Type": hazard_type,
                            "Location": location,
                            "Description": description,
                            "Latitude": lat,
                            "Longitude": lon
                        }

                        os.makedirs("data", exist_ok=True)

                        file_path = "data/hazard_reports.csv"

                        new_report = pd.DataFrame([report])

                        if os.path.exists(file_path):
                            new_report.to_csv(
                                file_path,
                                mode="a",
                                header=False,
                                index=False
                            )
                        else:
                            new_report.to_csv(
                                file_path,
                                index=False
                            )

                        st.success("✅ Hazard report submitted successfully!")

                except ValueError:
                    st.error("Please enter valid numeric coordinates.")

    st.divider()

    st.subheader("📋 Previous Hazard Reports")

    file_path = "data/hazard_reports.csv"

    if os.path.exists(file_path):

        reports = pd.read_csv(file_path)

        st.dataframe(reports, use_container_width=True)

        map_reports = reports.dropna(
            subset=["Latitude", "Longitude"]
        )

        if not map_reports.empty:
            st.subheader("🗺️ Reported Hazard Locations")

            st.map(
                map_reports.rename(
                    columns={
                        "Latitude": "latitude",
                        "Longitude": "longitude"
                    }
                )
            )
        else:
            st.info("No GPS locations available to display on the map.")

    else:
        st.info("No hazard reports submitted yet.")
