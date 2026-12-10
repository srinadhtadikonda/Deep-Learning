import streamlit as st
tab1, tab2 = st.tabs(["Python","SQL"])

with tab1:
    st.write("Python Notes")

with tab2:
    st.write("SQL Notes")
