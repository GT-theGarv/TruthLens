from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from model import userdto

app=FastAPI()
app.mount("/frontend", StaticFiles(directory="../frontend"), name="frontend")

@app.get("/")
def home():
    return FileResponse("../frontend/index.html")

@app.post("/login")
def login(User: userdto):
    return