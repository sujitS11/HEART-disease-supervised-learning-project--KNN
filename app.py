
"""
import streamlit as st
import pandas as pd
import joblib

model=joblib.load("KNN_heart.pkl")
scaler=joblib.load("scaler.pkl")
exe_columns=joblib.load("columns.pkl")

st.title("Smart Healthcare: Stroke Risk Prediction with AI By Sunny")
st.markdown("Providing the following details")

age=st.slider("Age",18,120,40)
sex=st.selectbox("SEX",["F","M"])
chest_pain=st.selectbox("Chest Pain Type",["ATA","NAP","TA","ASY"])
rest_bp=st.number_input("Resting Blood Pressure (mm,Hg)",80,200,120)
cholesterol=st.number_input("Cholesterol (mg/dl)",100,600,200)

fasting_bs=st.selectbox("Fasting Blood Sugar > 120 mg/dl",[0,1])
resting_ecg=st.selectbox("Resting Ecg",["Normal","ST","LVH"])
max_hr=st.slider("Max Heart Rate",60,220,150)
exercise_angina=st.selectbox("Exercise-Induced Angina",["Y","N"])
st_slop=st.selectbox("ST Slope",["Up","Flat","Down"])
old_pick=st.slider("Oldpeak (ST Depression)",0.0,6.0,1.0)

if st.button("Predict"):
    raw_input={
        'Age':age,
        'Sex_' + sex:1,
        'ChestPainType_'+chest_pain:1,
        'RestingBP':rest_bp, 
        'Cholesterol':cholesterol, 
        'FastingBS':fasting_bs,
        'RestingECG' + resting_ecg:1, 
        'MaxHR' :max_hr, 
        'ExerciseAngina'+exercise_angina :1, 
        'Oldpeak':old_pick, 
        'ST_Slope'+ st_slop : 1
    }
    dd_input=pd.DataFrame([raw_input])

    for col in exe_columns:
        if col not in dd_input.columns:
            dd_input[col]=0

        dd_input=dd_input[exe_columns]

        scaled_input=scaler.transform(dd_input)
        prediction=model.predict(scaled_input)[0]

        if prediction==1:
            st.error("Hight Risk of Heart Disease💔")
        else:
            st.success("Low Risk of heart disease❤️")

            
            """
import streamlit as st
import pandas as pd
import joblib

import pickle



import joblib



# Load models and preprocessing objects
model = joblib.load("KNN_heart.pkl")
scaler = joblib.load("scaler.pkl")
exe_columns = joblib.load("columns.pkl")

st.title("❤️❤️❤️Smart Healthcare: Heart Disease Prediction with AI By Sunny")
st.markdown("Providing the following details")

# Input fields
age = st.slider("Age", 18, 120, 40)
sex = st.selectbox("SEX", ["M", "F"])
chest_pain = st.selectbox("Chest Pain Type", ["ATA", "NAP", "TA", "ASY"])
rest_bp = st.number_input("Resting Blood Pressure (mm,Hg)", 80, 200, 120)
cholesterol = st.number_input("Cholesterol (mg/dl)", 100, 600, 200)
fasting_bs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", [0, 1])
resting_ecg = st.selectbox("Resting Ecg", ["Normal", "ST", "LVH"])
max_hr = st.slider("Max Heart Rate", 60, 220, 150)
exercise_angina = st.selectbox("Exercise-Induced Angina", ["Y", "N"])
st_slope = st.selectbox("ST Slope", ["Up", "Flat", "Down"])
old_peak = st.slider("Oldpeak (ST Depression)", 0.0, 6.0, 1.0)

if st.button("CHECK HEART DISEASE"):
    raw_input = {
      'Age': age,
      'Sex_' + sex: 1,
      'ChestPainType_' + chest_pain: 1,
      'RestingBP': rest_bp,
      'Cholesterol': cholesterol,
      'FastingBS': fasting_bs,
      'RestingECG_' + resting_ecg: 1,
      'MaxHR': max_hr,
      'ExerciseAngina_' + exercise_angina: 1,
      'Oldpeak': old_peak,
      'ST_Slope_' + st_slope: 1
  }
    dd_input = pd.DataFrame([raw_input])

    # Add missing columns
    for col in exe_columns:
        if col not in dd_input.columns:
            dd_input[col] = 0

    # Reorder columns
    dd_input = dd_input[exe_columns]

    

    # Scale and predict
    scaled_input = scaler.transform(dd_input)
    prediction = model.predict(scaled_input)[0]



    if prediction == 1:
        st.error("High Risk of Heart Disease 💔")
    else:
        st.success("Low Risk of Heart Disease ❤️")