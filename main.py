from fastapi import FastAPI, Request, Form, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from database import engine, get_db
import models
from hashing import Hash

app = FastAPI()
models.Base.metadata.create_all(bind=engine)

templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
def show_login(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


# ---------- SIGN UP ----------
@app.post("/signup", response_class=HTMLResponse)
def signup(
    request: Request,
    name: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    existing_user = db.query(models.User).filter(models.User.email == email).first()
    if existing_user:
        return templates.TemplateResponse("index.html", {
            "request": request,
            "signup_error": "Email already registered."
        })

    new_user = models.User(
        name=name,
        email=email,
        password=Hash.bcrypt(password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return templates.TemplateResponse("index.html", {
        "request": request,
        "signup_success": "Account created successfully. Please sign in."
    })


# ---------- LOGIN ----------
@app.post("/login", response_class=HTMLResponse)
def login(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    user = db.query(models.User).filter(models.User.email == username).first()
    if not user or not Hash.verify(user.password, password):
        return templates.TemplateResponse("index.html", {
            "request": request,
            "login_error": "Invalid credentials"
        })

    return templates.TemplateResponse("home.html", {"request": request, "name": user.name})
