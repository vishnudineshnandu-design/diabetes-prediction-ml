import streamlit as st

import pickle

import numpy as np


model = pickle.load(open("diabetes_model.pkl","rb"))


st.title("Diabetes Prediction System")


pregnancies = st.number_input("Pregnancies")

glucose = st.number_input("Glucose")

blood_pressure = st.number_input("Blood Pressure")

skin_thickness = st.number_input("Skin Thickness")

insulin = st.number_input("Insulin")

bmi = st.number_input("BMI")

diabetes_pedigree = st.number_input("Diabetes Pedigree Function")

age = st.number_input("Age")


if st.button("Predict"):

    data = np.array([[

        pregnancies,

        glucose,

        blood_pressure,

        skin_thickness,

        insulin,

        bmi,

        diabetes_pedigree,

        age

    ]])

    prediction = model.predict(data)


    if prediction[0] == 1:

        st.error("Patient has Diabetes")

    else:

        st.success("Patient does NOT have Diabetes")