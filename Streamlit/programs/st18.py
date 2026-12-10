import streamlit as st
st.title("Addition Calculator")
a=st.number_input("First Number")
b=st.number_input("second Number")
if st.button("Add"):
    st.success(a+b)