
import streamlit as st
import pandas as pd
import joblib

# --------------------------------
# 1. Page Configuration
# --------------------------------

st.set_page_config(
    page_title="Electricity Bill Prediction",
    page_icon="⚡",
    layout="centered"
)

# --------------------------------
# 2. Load Trained ML Model
# --------------------------------

@st.cache_resource
def load_model():
    return joblib.load("model.pkl")

model = load_model()

# --------------------------------
# 3. Application Heading
# --------------------------------

st.title("⚡ Smart Home Electricity Bill Prediction")

st.write(
    "Predict your electricity bill using Machine Learning."
)

st.write("Developed by Er Pavan Sain")

st.divider()

# --------------------------------
# 4. User Input Section
# --------------------------------

st.subheader("Enter Your Electricity Consumption Details")

col1, col2 = st.columns(2)

with col1:

    Fan = st.number_input(
        "Number of Fans",
        min_value=0,
        value=2,
        step=1
    )

    Refrigerator = st.number_input(
        "Number of Refrigerators",
        min_value=0,
        value=1,
        step=1
    )

    AirConditioner = st.number_input(
        "Number of Air Conditioners",
        min_value=0,
        value=1,
        step=1
    )

    Television = st.number_input(
        "Number of Televisions",
        min_value=0,
        value=1,
        step=1
    )

    Monitor = st.number_input(
        "Number of Monitors",
        min_value=0,
        value=1,
        step=1
    )

with col2:

    MotorPump = st.number_input(
        "Number of Motor Pumps",
        min_value=0,
        value=0,
        step=1
    )

    Month = st.selectbox(
        "Select Month",
        options=list(range(1, 13)),
        format_func=lambda x: [
            "January", "February", "March",
            "April", "May", "June",
            "July", "August", "September",
            "October", "November", "December"
        ][x-1]
    )


    MonthlyHours = st.number_input(
        "Monthly Usage Hours",
        min_value=0,
        value=100,
        step=1
    )

st.divider()

# --------------------------------
# 5. Prediction Button
# --------------------------------

if st.button("⚡ Predict Electricity Bill", use_container_width=True):

    try:

        # Create Input DataFrame

        input_data = pd.DataFrame({

            "Fan": [Fan],

            "Refrigerator": [Refrigerator],

            "AirConditioner": [AirConditioner],

            "Television": [Television],

            "Monitor": [Monitor],

            "MotorPump": [MotorPump],

            "Month": [Month],

            "MonthlyHours": [MonthlyHours]

        })

        # Match Model Training Features

        input_data = input_data[
            model.feature_names_in_
        ]

        # Prediction

        prediction = model.predict(input_data)

        # Display Result

        st.success("Prediction Successful!")

        st.metric(
            label="Predicted Electricity Bill",
            value=f"₹ {prediction[0]:,.2f}"
        )

        st.balloons()

    except Exception as e:

        st.error(f"Prediction Error: {e}")

# --------------------------------
# 6. Footer
# --------------------------------

st.divider()

st.caption(
    "Electricity Bill Prediction | "
    "Developed by Er Pavan Sain"
)


