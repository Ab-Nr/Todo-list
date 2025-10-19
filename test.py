from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def world():
    return {"message":"Hello there"}
