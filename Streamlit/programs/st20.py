import streamlit as st
from datetime import date
birth=st.date_input("Date of Birth")
today=date.today()
age=today.year-birth.year
st.write("Age:",age)