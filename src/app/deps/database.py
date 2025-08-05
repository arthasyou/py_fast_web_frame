"""
Database dependencies.
"""
from typing import Generator

from app.db.session import SessionLocal


def get_db() -> Generator:
    """
    Database dependency to be used in path operations.
    """
    if SessionLocal is None:
        raise RuntimeError("Database not configured. Please set DATABASE_URL in environment variables.")
    
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()