import streamlit as st

# Title
st.title("🎓 Student Grade Calculator")

# Sidebar
st.sidebar.header("Enter Student Details")

# Input Fields
name = st.text_input("Enter Student Name")
marks = st.number_input("Enter Marks (0-100)", min_value=0, max_value=100)

# Grade Calculation Function
def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 75:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "Fail"

# Button
if st.button("Calculate Grade"):
    if name:
        grade = calculate_grade(marks)
        st.success(f"Student Name: {name}")
        st.info(f"Marks: {marks}")
        st.write(f"Grade: {grade}")
    else:
        st.warning("Please enter student name")