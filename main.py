from fastapi import FastAPI
from fastapi import status
from pydantic import BaseModel

app = FastAPI()


@app.get("/hello/")
def alpha(name:str):
    return {"message":"Hello World"}


@app.get("/home")
def beta(name:str,age:int):
    return {"name":name,"age":age}

@app.post("/create", status_code=status.HTTP_201_CREATED)
def create_something():
    return {"success": True}

class User(BaseModel):
    name:str
    age:int
    email:str

@app.post("/users/")
def create_user(user: User):
    return {"message":"User created","user_data":user}

class UserIn(BaseModel):
    name:str
    email:str
    password:str

class UserOut(BaseModel):
    name:str
    email:str

@app.post("/details",response_model=UserOut)
def user_details(user:UserIn):
    return user