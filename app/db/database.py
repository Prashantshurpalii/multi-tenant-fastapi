from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import time

DATABASE_URL = "postgresql://postgres:postgres@db:5432/users"

engine = None

for i in range(10):
    try:
        engine = create_engine(DATABASE_URL)
        conn = engine.connect()
        conn.close()
        print("✅ DB connected")
        break
    except Exception:
        print("⏳ Waiting for DB...")
        time.sleep(2)

if engine is None:
    raise Exception("DB not ready")


SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()