import streamlit as st
weight=st.number_input("Weight (kg)")
height=st.number_input("Height(m)")
if st.button("Calculate BMI"):
    bmi=weight/(height**2)
    st.success(f"BMI={bmi:.2f}")
