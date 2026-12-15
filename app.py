import streamlit as st

st.set_page_config(page_title="Python Exam Demo", page_icon="🐍", layout="centered")

st.title("🐍 Python Exam Demo")
st.write("A simple app to test your Streamlit deployment.")

name = st.text_input("Enter your name")
number = st.number_input("Enter a number", step=1)

if st.button("Submit"):
    if name.strip():
        st.success(f"Hello, {name}! Your app is working.")
        st.write(f"Double of {int(number)} is **{int(number) * 2}**.")
    else:
        st.warning("Please enter your name first.")

st.caption("Built with Python and Streamlit.")
