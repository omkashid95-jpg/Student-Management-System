import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Student Manager", page_icon="🎓", layout="centered")

st.title("🎓 Student Management System")

menu = st.sidebar.selectbox("Choose Action", ["View Students", "Add Student", "Update Student", "Delete Student"])

# ------------------ VIEW ------------------
if menu == "View Students":
    st.subheader("📋 All Students")

    if st.button("Load Students"):
        res = requests.get(f"{BASE_URL}/students")
        data = res.json()

        if data:
            for student in data:
                st.write(f"🆔 {student['rollno']} | 👤 {student['student_Name']} | 📍 {student['student_Address']}")
        else:
            st.warning("No students found")

# ------------------ ADD ------------------
elif menu == "Add Student":
    st.subheader("➕ Add New Student")

    name = st.text_input("Student Name")
    roll = st.number_input("Roll No", step=1)
    address = st.text_input("Address")

    if st.button("Add Student"):
        res = requests.post(
            f"{BASE_URL}/students",
            params={
                "newstudent": name,
                "newroll_no": roll,
                "newstudent_Address": address
            }
        )
        st.success(res.text)

# ------------------ UPDATE ------------------
elif menu == "Update Student":
    st.subheader("✏️ Update Address")

    roll = st.number_input("Enter Roll No", step=1)
    new_address = st.text_input("New Address")

    if st.button("Update"):
        res = requests.put(
            f"{BASE_URL}/students/{roll}",
            params={"newAddress": new_address}
        )
        st.success(res.text)

# ------------------ DELETE ------------------
elif menu == "Delete Student":
    st.subheader("🗑️ Delete Student")

    roll = st.number_input("Enter Roll No", step=1)

    if st.button("Delete"):
        res = requests.delete(f"{BASE_URL}/students/{roll}")
        st.warning(res.text)