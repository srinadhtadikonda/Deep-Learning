import streamlit as st
st.sidebar.title("Menu")

option = st.sidebar.selectbox(
    "Choose",
    ["Home","About","Contact"]
)

st.write(option)
