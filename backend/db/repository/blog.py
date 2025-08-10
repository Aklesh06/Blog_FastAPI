from sqlalchemy.orm import Session
from schemas.blog import CreateBlog, UpdateBlog
from db.models.blog import Blog

def create_new_blog(blog: CreateBlog, db: Session, author_id: int = 1) -> Blog:
    new_blog = Blog(
        title = blog.title,
        slug = blog.slug,
        content = blog.content,
        author_id = author_id
    )

    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

def retrive_blog_by_id(id: int, db: Session) -> Blog:
    blog = db.query(Blog).filter(Blog.id == id).first()
    return blog

def retrive_all_blogs(db: Session):
    blogs = db.query(Blog).filter(Blog.is_active == True).all()
    return blogs

def updated_blog_by_id(id: int, db: Session, blog: UpdateBlog, author_id: int) -> Blog:
    existing_blog = db.query(Blog).filter(Blog.id == id).first()
    if not existing_blog:
        return {"error": f"Blog with id {id} not found"}
    if existing_blog.author_id != author_id:
        return {"error": "You are not authorized to update this blog"}
    existing_blog.title = blog.title
    existing_blog.content = blog.content

    db.commit()
    db.refresh(existing_blog)
    return existing_blog

def delete_blog_by_id(id: int, db: Session, author_id: int) -> bool:
    blog = db.query(Blog).filter(Blog.id == id).first()
    if not blog:
        return {"error": f"Blog with id {id} not found"}
    if blog.author_id != author_id:
        return {"error": "You are not authorized to delete this blog"}
    db.delete(blog)
    db.commit()
    return True