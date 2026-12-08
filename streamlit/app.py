
import streamlit as st
import pandas as pd
import numpy as np

## Title of the application

st.title("My Streamlit Application")

st.write("This is a simple Streamlit application that demonstrates basic functionality.")


## create a simple DataFrame

df = pd.DataFrame({
    'Column 1': np.random.rand(10),
    'Column 2': np.random.rand(10)
})

st.write("Here is a simple DataFrame:")
st.dataframe(df)


# create a line chaat
st.write("Here is a simple line chart:")

chat_data = pd.DataFrame(
    np.random.rand(20,2), columns=['X', 'Y'])

st.line_chart(chat_data)

x = st.slider('x')  # 👈 this is a widget
st.write(x, 'squared is', x * x)