import streamlit as st
import pickle
import numpy as np

model,scaler=pickle.load(open('train.sav','rb'))
st.title("🌦️ Rain Prediction App")
st.write("Enter Temperature and Humidity to predict if it will rain tomorrow.")

temperature = st.number_input("Temperature (°C)", min_value=0, max_value=50, step=1)
humidity = st.number_input("Humidity (%)", min_value=0, max_value=100, step=1)

if st.button("Predict"):
    # Prepare data for prediction
    features = np.array([[temperature, humidity]])
  
    prediction = model.predict(features)[0]
    
    if prediction == 1:
        st.success("🌧️ It will rain tomorrow!")
    else:
        st.info("☀️ No rain tomorrow.")