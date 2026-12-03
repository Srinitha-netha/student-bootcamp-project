from fastapi import FastAPI
from supabase import create_client

app=FastAPI()

@app.get("/")
def root():
    return{
        "Message":"Welcome to the Student Management System"
    }