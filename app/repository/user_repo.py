from sqlalchemy.orm import Session
from app.models.users import User


def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()


def create_user(db: Session, email: str, password: str, org_id: int):
    user = User(
        email=email,
        password=password,
        org_id=org_id  
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user