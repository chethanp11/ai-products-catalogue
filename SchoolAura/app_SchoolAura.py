import sys
import os
sys.path.append(os.path.dirname(__file__))

import streamlit as st
from main_SchoolAura import SchoolERP

erp = SchoolERP()

def display_welcome_message():
    st.title("School ERP")

def login_screen():
    display_welcome_message()
    role = st.selectbox("Select User Type", ["Teacher", "Student", "Admin"])
    user_id = st.text_input(f"{role} ID")
    password = st.text_input("Password", type="password")
    
    if st.button("Login"):
        if user_id and password:
            if erp.authenticate(role.lower(), user_id, password):
                st.success(f"Welcome, {role}!")
            else:
                st.error("Invalid credentials")
        else:
            st.error("Please fill in all fields")

def main():
    st.set_page_config(page_title="School ERP", layout="centered")
    login_screen()

if __name__ == "__main__":
    main()