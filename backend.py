from fastapi import FastAPI
from supabase import create_client
from fastapi import File,UploadFile,Form


fastapi_obj=FastAPI()
SUPABASE_URL="https://fyitbphltmmuoiwpgsjm.supabase.co"
SUPABASE_PUBLISHABLE_KEY="sb_publishable_KoovYlWZvDQDaK7xfm9-Mw_b0GS4ZAN"

supabase_obj=create_client(SUPABASE_URL,SUPABASE_PUBLISHABLE_KEY)

import uuid
import os

# @fastapi_obj.post("/upload")
# async def upload_file(
#     name: str = Form(...),
#     file: UploadFile = File(...)
# ):

#     file_content = await file.read()

#     file_path = str(uuid.uuid4()) + "_" + os.path.basename(file.filename)

#     # Upload to Supabase Storage
#     supabase_obj.storage.from_("uploads").upload(
#         file_path,
#         file_content,
#         {"content-type": file.content_type}
#     )

#     # Generate URL
#     file_url = supabase_obj.storage.from_("uploads").get_public_url(
#         file_path
#     )

#     # Insert URL into database
#     result = supabase_obj.table("student_files").insert({
#         "name": name,
#         "file_name": file.filename,
#         "file_url": file_url
#     }).execute()

#     return {
#         "message": "File uploaded successfully",
#         "file_url": file_url
#     }


@fastapi_obj.post("/login")
def login(incoming_data_from_login_form: dict):
    print("EMAIL RECEIVED:", repr(incoming_data_from_login_form["email"]))

    all_users = supabase_obj.table("users").select("email").execute()
    print("USERS FROM DATABASE:", all_users.data)

    matched_row = supabase_obj.table("users").select(
        "id, name, email, password, role"
    ).eq(
        "email", incoming_data_from_login_form["email"].strip()
    ).execute()

    main_res = matched_row.data

    print("Email matching records:", len(main_res))

    if len(main_res) == 0:
        return {
            "message": "Email not found in database"
        }

    if main_res[0]["password"] != incoming_data_from_login_form["password"]:
        return {
            "message": "Incorrect password"
        }

    if main_res[0]["role"] != incoming_data_from_login_form["role"]:
        return {
            "message": "Incorrect role"
        }

    return {
        "message": "Successfully logged in",
        "email": main_res[0]["email"],
        "id": main_res[0]["id"],
        "role": main_res[0]["role"]
    }


@fastapi_obj.post("/registration")
def registration(incoming_data_from_login_form:dict):
    print(incoming_data_from_login_form)
    res_from_table=supabase_obj.table("users").insert(incoming_data_from_login_form).execute()
    print(res_from_table,"res from supabase")

    if res_from_table.data:
        return {
            "message":"Successsfully registered"
        }



