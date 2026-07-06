import joblib
import streamlit as st
import numpy as np 

model = joblib.load("model.pkl")

st.title("House Price Forcasting")

st.divider()

st.write("This application uses a Machine Learning model to estimate house prices based on "
    "property features such as the number of bedrooms, bathrooms, living area, house "
    "condition, and nearby schools.")

st.divider()

bedrooms = st.number_input("Number of bedrooms", min_value=0, value=0)
bathrooms = st.number_input("Number of bathrooms", min_value=0, value=0)
livingarea = st.number_input("Living area", min_value=0, value=2000)
condition = st.number_input("Condition", min_value=0, value=3)
numberofschools = st.number_input("Number of schools nearby", min_value=0, value=0)

st.divider()

X = [[bedrooms, bathrooms, livingarea, condition, numberofschools]]

predictbutton = st.button("Predict!")


if predictbutton:

    st.balloons()

    X_array = np.array(X)

    prediction = model.predict(X_array)

    st.success(f"Price prediction is INR {prediction[0]:,.2f}")
else:
    st.write("Please use predict button after entering values")