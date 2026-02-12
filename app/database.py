"""
Database connection and session management.
Handles SQLAlchemy engine and session factory setup.
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.pool import NullPool
import os

# Use psycopg (v3) instead of psycopg2
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://crud_user:test1234@postgres:5432/crud_db"
)

engine = create_engine(
    DATABASE_URL,
    poolclass=NullPool,
    echo=False
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()