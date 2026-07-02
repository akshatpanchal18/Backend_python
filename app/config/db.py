# app/database/db.py

from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from app.config.setting import settings

engine = create_engine(
    settings.DATABASE_URL,
    echo=False,          # Set True to log SQL queries during development
    pool_pre_ping=True,  # Prevent stale database connections
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False,
)


class Base(DeclarativeBase):
    pass

from app.model import *

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def test_connection():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version();"))
        print(result.scalar())