import streamlit as st
import pandas as pd

st.title("My Streamlit Application")

name = st.text_input("Enter your name: ")
if name:
    st.write(f"Hello, {name}!")
    

age = st.slider('Select your age:' , 0 , 100 , 20)  

option = st.selectbox("Select your favorite color:", ["Red", "Green", "Blue"])
st.write(f"Your favorite color is {option}.")


upload = st.file_uploader("Upload a file:", type = "csv")

if upload is not None:
    df = pd.read_csv(upload)
    st.write("Here is the uploaded DataFrame:")
    st.dataframe(df)
