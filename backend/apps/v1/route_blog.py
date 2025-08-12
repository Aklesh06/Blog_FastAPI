from typing import Optional
from fastapi import APIRouter, Request, Depends
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from db.session import get_db
from db.repository.blog import retrive_all_blogs, retrive_blog_by_id

templates = Jinja2Templates(directory="templates")
router = APIRouter()

@router.get("/")
def home(request: Request, db: Session = Depends(get_db), alert: Optional[str] = None):
    blogs = retrive_all_blogs(db=db)
    context = {"request": request, "blogs": blogs, "alert": alert}
    return templates.TemplateResponse("blogs/home.html",context = context)

@router.get("/app/blog/{id}")
def blog_detail(request: Request, id: int, db: Session = Depends(get_db)):
    blog = retrive_blog_by_id(id=id, db=db)
    context = {"request": request, "blog": blog}
    return templates.TemplateResponse("blogs/blog_detail.html", context=context)


