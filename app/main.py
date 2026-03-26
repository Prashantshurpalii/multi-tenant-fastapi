from dotenv import load_dotenv
from fastapi import FastAPI
from app.api import user_routes
from app.db.database import engine, Base

from app.models.users import User
from app.models.organization import Organization

load_dotenv()

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(user_routes.router)