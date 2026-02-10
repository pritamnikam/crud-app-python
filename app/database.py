"""
Database connection and session management.
Handles SQLAlchemy engine and session factory setup.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from typing import Generator

from .config import get_config

# Load configuration
config = get_config()

# Create declarative base for ORM models
Base = declarative_base()

# Create database engine
engine = create_engine(
    config.DATABASE_URL,
    echo=config.SQLALCHEMY_ECHO,
    pool_pre_ping=config.SQLALCHEMY_POOL_PRE_PING,
    pool_size=config.SQLALCHEMY_POOL_SIZE,
    max_overflow=config.SQLALCHEMY_MAX_OVERFLOW,
)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator:
    """
    Dependency for database session.
    Yields a database session and ensures it's closed after use.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    """Create all database tables"""
    Base.metadata.create_all(bind=engine)


def drop_db() -> None:
    """Drop all database tables (use with caution)"""
    Base.metadata.drop_all(bind=engine)
