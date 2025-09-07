import streamlit as st

st.title("Hello streamlit")
st.write("This is a simple streamlit app")

name = st.text_input("Enter your name:")
st.write(f"hello, {name}!")

if st.button("click me"):
    st.write("Button clicked")

# sliders
age = st.slider("Select your age:", 5, 100, 15)  # 15 default
st.write(f"your age is {age}.")
