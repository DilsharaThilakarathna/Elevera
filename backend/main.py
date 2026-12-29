from fastapi import FastAPI

app = FastAPI(title="Elevera API")

@app.get("/")
def home():
    return {
        "message": "Welcome to Elevera API"
    }