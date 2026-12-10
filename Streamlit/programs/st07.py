from PIL import Image
import streamlit as st

img = Image.open("d:/jpg/03.jpg")
st.image(img)
st.video("d:/video/05.mp4")

st.audio("D:/audio/ISmart Shankar/song01.mp3")
