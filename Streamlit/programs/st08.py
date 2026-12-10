import time
import streamlit as st
progress = st.progress(0)

for i in range(101):
    progress.progress(i)
    time.sleep(0.05)
if st.button("Celebrate"):
    st.balloons()
if st.button("Snow"):
    st.snow()
