from schemas.user import UserCreate
from core.hashing import Hashing
from db.models.user import User
from sqlalchemy.orm import Session

def create_new_user(user: UserCreate, db: Session) -> User:
    new_user = User(
        email=user.email,
        password=Hashing.get_password_hash(user.password),
        is_active=True
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user