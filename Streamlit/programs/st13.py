import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
st.title("Sales Data Analysis Dashboard")
uploaded_file = st.file_uploader(
    "Upload Sales CSV",
    type=["csv"]
)
if uploaded_file:

    df = pd.read_csv(uploaded_file)

    st.write(df)
st.write("Rows :", df.shape[0])
st.write("Columns :", df.shape[1])
st.write(df.dtypes)
st.write(df.describe())
st.write(df.isnull().sum())
category = st.selectbox(
    "Select Category",
    df["Category"].unique()
)

filtered = df[df["Category"] == category]

st.write(filtered)
df["Sales"] = df["Quantity"] * df["Price"]

st.write(df)
st.metric(
    "Total Revenue",
    f"₹{df['Sales'].sum():,}"
)

top=df.loc[df["Sales"].idxmax()]
st.success(
    f"Highest Selling Product:{top['Product']}"
)
st.bar_chart(df.set_index("Product")["Sales"])

st.line_chart(df["Sales"])

#Pie chart
fig, ax = plt.subplots()
sales = df.groupby("Category")["Sales"].sum()
ax.pie(
    sales,
    labels=sales.index,
    autopct="%1.1f%%")
st.pyplot(fig)
csv=df.to_csv(index=False)
st.download_button(
    "Download CSV",
    csv,
    "processed.csv",
    "text/csv"
)

prediction = model.predict([[1500,3,2]])

st.write("Predicted Price")

st.success(f"₹{prediction[0]:,.2f}")
