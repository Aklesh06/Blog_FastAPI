from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy.orm import Session
from db.session import get_db
from schemas.blog import CreateBlog, ShowBlog, UpdateBlog
from db.repository.blog import create_new_blog, retrive_blog_by_id, retrive_all_blogs, updated_blog_by_id, delete_blog_by_id
from typing import List
from apis.v1.route_login import get_current_user
from db.models.user import User


router = APIRouter()

@router.post("/", response_model=ShowBlog, status_code=status.HTTP_201_CREATED)
def create_blog(blog: CreateBlog, db: Session = Depends(get_db)):
    blog = create_new_blog(blog=blog, db=db, author_id = 1)
    return blog

@router.get("/{id}", response_model=ShowBlog, status_code=status.HTTP_200_OK)
def get_blog(id: int, db: Session = Depends(get_db)):
    blog = retrive_blog_by_id(id=id,db=db)
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id: {id} not found")
    return blog

@router.get("", response_model=List[ShowBlog], status_code=status.HTTP_200_OK)
def get_all_blogs(db: Session = Depends(get_db)):
    blogs = retrive_all_blogs(db=db)
    if not blogs:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No blogs found")
    return blogs

@router.put("/{id}", response_model=ShowBlog, status_code=status.HTTP_200_OK)
def update_blog(id: int, blog: UpdateBlog, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    updateing_blog = updated_blog_by_id(id=id, db=db, blog=blog, author_id= current_user.id)
    if isinstance(updateing_blog, dict):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=updateing_blog.get("error"))
    return updateing_blog

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_blog(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    is_deleted = delete_blog_by_id(id=id, db=db, author_id=current_user.id)
    if is_deleted.get("error"):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=is_deleted.get("error"))
    return {"detail": "Blog deleted successfully"}