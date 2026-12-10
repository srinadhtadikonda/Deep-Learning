import pandas as pd
import streamlit as st

df = pd.DataFrame({
    "Name":["A","B","C"],
    "Marks":[80,90,85]
})

st.table(df)
st.dataframe(df)
