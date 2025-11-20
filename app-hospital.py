import streamlit as st
import pandas as pd

st.title("Hospital Admissions Dashboard")

# Load the CSV file
df = pd.read_csv("hospital_admission.csv")  # make sure the name matches your file

st.write("Here is a preview of the data:")
st.dataframe(df)