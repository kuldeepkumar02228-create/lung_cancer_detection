import streamlit as st
import pickle
import numpy as np

# 1. Load your saved model
# Make sure "lung_cancer_model.pkl" is in the same folder as this notebook!
with open("lung_cancer_model.pkl", "rb") as file:
    model = pickle.load(file)

# 2. Design the Web Page
st.set_page_config(page_title="Lung Cancer Detector", page_icon="🫁")
st.title("Lung Cancer Prediction System")
st.markdown("---")

st.info("Please enter the patient's clinical details below.")

# 3. Create the Input Form (Match these to your dataset columns)
col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", 1, 100, 25)
    gender = st.selectbox("Gender", [1, 2], format_func=lambda x: "Male" if x==1 else "Female")
    smoking = st.selectbox("Smoking", [1, 2], format_func=lambda x: "Yes" if x==2 else "No")

with col2:
    yellow_fingers = st.selectbox("Yellow Fingers", [1, 2], format_func=lambda x: "Yes" if x==2 else "No")
    anxiety = st.selectbox("Anxiety", [1, 2], format_func=lambda x: "Yes" if x==2 else "No")

# 4. The Prediction Button
if st.button("Generate Prediction"):
    # Convert inputs into the array format your model expects
    # NOTE: You must include ALL features here in the exact order you trained them!
    features = np.array([[age, gender, smoking, yellow_fingers, anxiety]]) 

    prediction = model.predict(features)

    st.markdown("---")
    if prediction[0] == 1:
        st.error("### Result: High Risk of Lung Cancer")
        st.warning("Recommendation: Immediate consultation with an Oncologist.")
    else:
        st.success("### Result: Low Risk")
        st.write("The model suggests the patient is currently in a low-risk category.")
