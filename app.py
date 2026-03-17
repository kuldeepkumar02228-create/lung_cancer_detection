import streamlit as st
import pickle
import numpy as np

# Load the model
with open("lung_cancer_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("🫁 Lung Cancer Prediction System")
st.write("Enter the patient details based on the 15 required clinical attributes.")

# Creating 3 columns for a better layout
col1, col2, col3 = st.columns(3)

with col1:
    gender = st.selectbox("GENDER", [1, 2], format_func=lambda x: "Male" if x==1 else "Female")
    age = st.number_input("AGE", 1, 100, 25)
    smoking = st.selectbox("SMOKING", [1, 2], format_func=lambda x: "Yes" if x==2 else "No")
    yellow_fingers = st.selectbox("YELLOW_FINGERS", [1, 2], format_func=lambda x: "Yes" if x==2 else "No")
    anxiety = st.selectbox("ANXIETY", [1, 2], format_func=lambda x: "Yes" if x==2 else "No")

with col2:
    peer_pressure = st.selectbox("PEER_PRESSURE", [1, 2], format_func=lambda x: "Yes" if x==2 else "No")
    chronic_disease = st.selectbox("CHRONIC DISEASE", [1, 2], format_func=lambda x: "Yes" if x==2 else "No")
    fatigue = st.selectbox("FATIGUE", [1, 2], format_func=lambda x: "Yes" if x==2 else "No")
    allergy = st.selectbox("ALLERGY", [1, 2], format_func=lambda x: "Yes" if x==2 else "No")
    wheezing = st.selectbox("WHEEZING", [1, 2], format_func=lambda x: "Yes" if x==2 else "No")

with col3:
    alcohol = st.selectbox("ALCOHOL CONSUMING", [1, 2], format_func=lambda x: "Yes" if x==2 else "No")
    coughing = st.selectbox("COUGHING", [1, 2], format_func=lambda x: "Yes" if x==2 else "No")
    short_breath = st.selectbox("SHORTNESS OF BREATH", [1, 2], format_func=lambda x: "Yes" if x==2 else "No")
    swallowing = st.selectbox("SWALLOWING DIFFICULTY", [1, 2], format_func=lambda x: "Yes" if x==2 else "No")
    chest_pain = st.selectbox("CHEST PAIN", [1, 2], format_func=lambda x: "Yes" if x==2 else "No")

# Prediction logic
if st.button("Generate Prediction"):
    # The order below matches your list EXACTLY
    input_data = np.array([[
        gender, age, smoking, yellow_fingers, anxiety, 
        peer_pressure, chronic_disease, fatigue, allergy, 
        wheezing, alcohol, coughing, short_breath, 
        swallowing, chest_pain
    ]])
    
    prediction = model.predict(input_data)
    
    st.markdown("---")
    if prediction[0] == 1:
        st.error("### Result: High Risk of Lung Cancer")
    else:
        st.success("### Result: Low Risk / Negative")
