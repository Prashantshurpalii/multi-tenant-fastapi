from app.models.organization import Organization
from sqlalchemy.orm import Session

def get_org_by_name(db: Session, name: str):
    return db.query(Organization).filter(Organization.name == name).first()

def create_org(db: Session, name: str):
    org = Organization(name=name)
    db.add(org)
    db.commit()
    db.refresh(org)
    return org