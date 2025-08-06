from fastapi import FastAPI
from app.config import settings

app = FastAPI(title="ResumeMate API")

@app.get("/")
def read_root():
    return {"message": "Welcome to ResumeMate API!"}