from fastapi import FastAPI,Depends, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models import User,Task
from passlib.context import CryptContext

Base.metadata.createall(bind = engine)

app = FastAPI
templates = Jinja2Templates(directory="templates")
pwd_content = CryptContext(schemes=["bcrypt"], deprecated = "auto")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/register", response_class=HTMLResponse)
def register_page(request: Request):
    return templates.TemplateResponse("register.html",{"request":request})

@app.post("/register")
def register(
    
)