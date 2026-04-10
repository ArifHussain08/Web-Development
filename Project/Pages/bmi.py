import streamlit as st

st.title("BMI Calculator")

weight = st.number_input("Weight (kg)")
height = st.number_input("Height (m)")

if st.button("Calculate BMI"):
    if height > 0:
        bmi = weight / (height ** 2)
        st.success(f"BMI = {bmi:.2f}")

        if bmi < 18.5:
            st.info("Underweight")
        elif bmi < 24.9:
            st.info("Normal")
        elif bmi < 29.9:
            st.info("Overweight")
        else:
            st.info("Obese")
    else:
        st.error("Height must be > 0")