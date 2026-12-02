import streamlit as st
import requests

st.title("Malla Reddy Students Bootcamp")
t1,t2=st.tabs(["Login","Register"])
# t1,t2,t3 = st.tabs(["Login","Register","Upload"])

with t1:
    with st.form("LoginForm"):
        email=st.text_input("Email",placeholder="Ex: xyz12@gmail.com")
        password=st.text_input("Password",type="password",placeholder="Enter your password")
        role=st.selectbox("Role",["Trainer","Student"])
        login_submit_button=st.form_submit_button("Login")

        if login_submit_button:
            payload={
                "email":email,
                "password":password,
                "role":role
            }
            res_from_be=requests.post("http://127.0.0.1:8000/login",json=payload)
            main_res=res_from_be.json()
            st.write(main_res)

            if main_res.get("message") == "Successfully logged in":

                if main_res["role"] == "Trainer":
                    st.switch_page("pages/trainer_dashboard.py")

                elif main_res["role"] == "Student":
                    st.switch_page("pages/student_dashboard.py")

            else:
                st.error(main_res["message"])

with t2:
    with st.form("RegisterForm"):
        name=st.text_input("Name",placeholder="Ex: Srinitha")
        email=st.text_input("Email",placeholder="Ex: xyz12@gmail.com")
        password=st.text_input("Password",type="password",placeholder="Enter your password")
        confirm_password=st.text_input("Confirm Password",type="password",placeholder="Re-Enter your password")
        role=st.selectbox("Role",["Trainer","Student"])
        register_submit_btn=st.form_submit_button("Register")

        if register_submit_btn:
            payload={
                "name":name,
                "email":email,
                "password":password,
                "role":role
            }
            if password==confirm_password:
                res_from_be=requests.post("http://127.0.0.1:8000/registration",json=payload)

                if res_from_be.status_code==200:
                    main_res=res_from_be.json()
                    st.write(main_res)



# with t3:

#     with st.form("UploadForm"):

#         name = st.text_input(
#             "Enter your name",
#             placeholder="Ex: Srinitha"
#         )

#         uploaded_file = st.file_uploader(
#             "Choose a file",
#             type=["png", "jpg", "jpeg", "pdf"]
#         )

#         upload_submit_btn = st.form_submit_button("Upload")

#         if upload_submit_btn:

#             if name and uploaded_file is not None:

#                 files = {
#                     "file": (
#                         uploaded_file.name,
#                         uploaded_file.getvalue(),
#                         uploaded_file.type
#                     )
#                 }

#                 payload = {
#                     "name": name
#                 }

#                 response = requests.post(
#                     "http://127.0.0.1:8000/upload",
#                     data=payload,
#                     files=files
#                 )

#                 if response.status_code == 200:
#                     st.success("File uploaded successfully!")
#                     st.write(response.json())

#                 else:
#                     st.error(response.text)

#             else:
#                 st.warning("Enter your name and select a file")
