import streamlit as st
import requests
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

st.title("Amdocs AI-Powered Task Optimizer")

st.subheader("Employee Mood Detection System")

# INPUTS
employee_name = st.text_input("Enter Employee Name")

employee_text = st.text_area("How are you feeling today?")

# BUTTON
if st.button("Analyze Emotion"):

    url = "http://127.0.0.1:5000/analyze"

    data = {
        "employee_name": employee_name,
        "text": employee_text
    }

    response = requests.post(url, json=data)

    result = response.json()

    st.success("Analysis Completed")

    st.write("Mood:", result['mood'])

    st.write("Sentiment Score:", result['score'])

    st.write("Recommended Task:", result['recommended_task'])

    st.write("Alert:", result['alert'])

# SHOW DATABASE
st.subheader("Employee Mood History")

try:

    conn = sqlite3.connect('employee_moods.db')

    df = pd.read_sql_query("SELECT * FROM moods", conn)

    st.dataframe(df)

    conn.close()

except:
    st.warning("No data available")

# ANALYTICS
st.subheader("Team Mood Analytics")

try:

    mood_counts = df['mood'].value_counts()

    fig, ax = plt.subplots()

    mood_counts.plot(kind='bar', ax=ax)

    st.pyplot(fig)

except:
    st.warning("No analytics available")