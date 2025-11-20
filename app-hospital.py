import streamlit as st
import pandas as pd

st.title("Hospital Admissions Dashboard")

st.write(
    "Upload your hospital admissions dataset to analyze patient admission trends over time."
)

# Allow the user to upload the hospital dataset
uploaded_file = st.file_uploader("Upload hospital admissions CSV file", type=["csv"])

#Display head and tail of the data(if statement tells streamlit to only run file if provided)
if uploaded_file is not None:
    #Read the uploaded CSV into a DataFrame
    df = pd.read_csv(uploaded_file)

    st.subheader("Data Preview")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**First 5 rows (head)**")
        st.dataframe(df.head())

    with col2:
        st.markdown("**Last 5 rows (tail)**")
        st.dataframe(df.tail())

    #Summary of statistical properties on numerical data
    st.subheader("Summary Statistics (Numerical Data)")
    st.write(df.describe())

    #Calculate and display number of admissions per month
    st.subheader("Monthly Admissions")
    df["D.O.A"] = pd.to_datetime(df["D.O.A"], errors="coerce")  #convert DOA to datetime
    admissions = df.dropna(subset=["D.O.A"]).copy() #drop rows with invalid date
    admissions["Month"] = admissions["D.O.A"].dt.to_period("M").dt.to_timestamp() #month-year
    #count admissions
    admissions_per_month = (
        admissions.groupby("Month").size().reset_index(name="Admissions")
        .sort_values("Month")
    )
    st.markdown("**Admissions per Month (Table)**")
    st.dataframe(admissions_per_month)

    #Visualize monthly admissions (bar or line chart)
    st.bar_chart(admissions_per_month.set_index("Month")["Admissions"])

else:
    st.info("Please upload your hospital_admission.csv file to begin.")
