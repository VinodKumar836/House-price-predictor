import streamlit as st
import pandas as pd
import numpy as np
import joblib
model=joblib.load(r"C:\Users\hp\Project work\House price predictor\models\model.pkl")
st.title("House price predictor")
AREA=st.number_input("Area (sq meter)")
ROOM=st.number_input("Number of rooms")
FLOOR=st.number_input("Floor")

if st.button("Predict price"):
    input_df=pd.DataFrame({"AREA":[AREA],"FLOOR":[FLOOR],"ROOM":[ROOM]})
    prediction=model.predict(input_df)
    st.success(f"Predicted price : Rs.{np.round(prediction[0],2)}")