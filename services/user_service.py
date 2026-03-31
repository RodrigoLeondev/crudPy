from model.model import User
from sqlalchemy.orm import Session
from schema.user_schema import UserCreate

def create_user(db: Session, user: UserCreate):
    user_instance = User(**user.model_dump())
    db.add(user_instance)
    db.commit()
    db.refresh(user_instance)
    return user_instance

def get_user(db: Session):
    return db.query(User).all()

def get_user_by_id(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()

def update_user(db: Session, user_id: int, user: UserCreate):
    user_instance = db.query(User).filter(User.id == user_id).first()
    if user_instance is None:
        return None
    for key, value in user.model_dump().items():
        setattr(user_instance, key, value)
    db.commit()
    db.refresh(user_instance)
    return user_instance

def delete_user(db: Session, user_id: int):
    user_instance = db.query(User).filter(User.id == user_id).first()
    if user_instance is None:
        return None
    db.delete(user_instance)
    db.commit()
    return user_instance