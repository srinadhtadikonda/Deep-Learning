import streamlit as st
name=st.text_input("Enter Student Name")
course=st.text_input("Enter Course Name")
if st.button("Submit"):
    st.success(f"Welcome {name}")
    st.write("Course:", course)