import streamlit as st


wt=st.number_input("Enter weight in Kgs:")
ht=st.number_input("Enter height in cm:")
if wt>0 and ht>0:
    bmi = round(wt / (ht/100)**2,2)
    st.write(f"BMI : {round(bmi,2)}")
