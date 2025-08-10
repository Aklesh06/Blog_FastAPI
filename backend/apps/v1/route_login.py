from fastapi import APIRouter, Request, Depends, responses, Form, status
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from db.session import get_db
from db.repository.user import create_new_user
from schemas.user import UserCreate
from pydantic.error_wrappers import ValidationError
import json
from apis.v1.route_login import authenticate_user
from core.security import create_access_token

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/register")
def register(request: Request):
    return templates.TemplateResponse("auth/register.html",{"request": request})

@router.post("/register")
def register(request: Request, email: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    errors = []
    try:
        user = UserCreate(email=email, password=password)
        create_new_user(user= user, db=db)
        return responses.RedirectResponse("/?alert=Successfully%20Registered", status_code=status.HTTP_302_FOUND)
    except ValidationError as e:
        error_list = json.loads(e.json())
        for item in error_list:
            errors.append(item.get("loc")[0] + ": " + item.get("msg"))
        context = {"request": request, "errors": errors}
        return templates.TemplateResponse("auth/register.html",context=context)

@router.get("/login")
def login(request: Request):
    return templates.TemplateResponse("auth/login.html", {"request": request})\
    
@router.post("/login")
def login(request: Request, email: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    errors = []
    user = authenticate_user(email=email, password=password, db=db)
    if not user:
        errors.append("Invalid credentials")
        context = {"request": request, "errors": errors, "email": email, "password": password}
        return templates.TemplateResponse("auth/login.html",context=context)
    access_token = create_access_token(data={"sub": user.email})
    response = responses.RedirectResponse("/?alert=Successfully%20Login", status_code=status.HTTP_302_FOUND)
    response.set_cookie(key="access_token", value=f"Bearer {access_token}", httponly=True)
    return response
    
    
