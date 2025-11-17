import streamlit as st
from datetime import date

st.title(" Age Calculator ")

dob = st.date_input("Please Enter Your data of birth")

today = date.today()

age = today.year - dob.year

st.subheader(f"You are {age} year's old")