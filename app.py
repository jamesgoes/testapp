import streamlit as st

st.set_page_config(page_title="My App", page_icon="🚀", layout="centered")

st.title("Hello, World!")
st.write("This is a basic Streamlit app hosted on Railway.")

name = st.text_input("What's your name?")
if name:
    st.success(f"Welcome, {name}! 👋")
