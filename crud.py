from sqlalchemy.orm import Session
import models

def create_user(db: Session, username: str, password: str, email: str = None):
    db_user = models.User(username=username, password=password, email=email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_users(db: Session):
    return db.query(models.User).all()

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def update_user(db: Session, user_id: int, username: str = None, email: str = None, is_active: bool = None):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        return None
    if username:
        user.username = username
    if email:
        user.email = email
    if is_active is not None:
        user.is_active = is_active
    db.commit()
    db.refresh(user)
    return user

def delete_user(db: Session, user_id: int):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        return None
    db.delete(user)
    db.commit()
    return True

def authenticate_user(db: Session, username: str, password: str):
    user = db.query(models.User).filter(models.User.username == username).first()
    if not user or user.password != password:
        return False
    return True
