import streamlit as st
import requests
import re

st.title("Student Registration")

with st.form("student_registration_form"):
    full_name=st.text_input("Full Name",placeholder="Enter your name")
    email=st.text_input("Email",placeholder="Enter your email")
    password=st.text_input("Password",type="password",placeholder="Enter your password")
    confirm_password=st.text_input("Confirm Password",type="password",placeholder="Re Enter your password")
    phone_number=st.text_input("Phone Number",placeholder="Enter your phone number")
    college=st.text_input("College/University",placeholder="Enter your College/University")
    course=st.text_input("Department/Course",placeholder="Enter your Department/Course")
    year_of_study=st.selectbox("Year of study",["Select your year","1st Year", "2nd Year", "3rd Year", "4th Year", "Others"],placeholder="select")
    registration_submit_button=st.form_submit_button("Register")

email_pattern=r"^[\w.-]+@[\w.-]+\.[A-Za-z]{2,}$"

if registration_submit_button:

    if not full_name or not email or not password or not confirm_password or not phone_number or not college or not course:
        st.error("please fill in all fields")
    elif not full_name.replace(" ", "").isalpha():
        st.error("Full name must contain only letters and spaces.")
    elif not re.fullmatch(email_pattern,email):
        st.error("Please enter valid email")
    elif password!=confirm_password:
        st.error("Passwords does not match")
    elif any(character.isspace() for character in password):
        st.error("Password must not contain spaces.")
    elif not phone_number.isdigit() or len(phone_number) != 10 or phone_number[0] not in "6789":
        st.error("Please enter a valid 10-digit Indian mobile number.")
    elif not college.replace(" ", "").isalpha():
        st.error("College name must contain only letters and spaces.")
    elif not course.replace(" ", "").isalpha():
        st.error("Department/Course must contain only letters and spaces.")
    elif year_of_study == "Select your year":
        st.error("Please select your year of study.")
    
    else:
            has_uppercase=False
            for character in password:
                if character.isupper():
                    has_uppercase=True
                
            has_lowercase=False
            for character in password:
                if character.islower():
                    has_lowercase=True
            
            has_number=False
            for character in password:
                if character.isdigit():
                    has_number=True
            
            has_special_character=False
            for character in password:
                if not character.isalnum() and not character.isspace():
                    has_special_character=True
                        
            if len(password)<8:
                st.error("password must contain atleast 8 characters")
            elif not has_uppercase:
                st.error("password must contain atleast one upper case letter")
            elif not has_lowercase:
                st.error("password must contain atleast one lower case letter")
            elif not has_number:
                st.error("password must contain atleast one digit")
            elif not has_special_character:
                st.error("password must contain atleast one special character")
            else:
                st.success("All fields are filled and valid!")