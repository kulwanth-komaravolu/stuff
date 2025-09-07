import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

st.title("Hello streamlit")
st.write("This is a simple streamlit app")

name = st.text_input("Enter your name:")
st.write(f"hello, {name}!")

if st.button("click me"):
    st.write("Button clicked")

# sliders
age = st.slider("Select your age:", 5, 100, 15)  # 15 default
st.write(f"your age is {age}.")

# matplotlib
x = np.linspace(0, 10, 100)
y = np.sin(x)

fig, ax = plt.subplots()
ax.plot(x, y)
st.pyplot(fig)

# pandas
df = pd.DataFrame({"name": ["Raju", "Thaman", "Radha"], "age": [25, 20, 27]})

st.write("Data Table")
st.dataframe(df)
