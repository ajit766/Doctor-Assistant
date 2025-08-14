from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.config import settings
import pymysql

# Create database engine with PyMySQL
engine = create_engine(
    settings.database_url.replace('mysql://', 'mysql+pymysql://'),
    pool_pre_ping=True,
    pool_recycle=300,
    echo=False  # Disable SQL logging for cleaner logs
)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create base class for models
Base = declarative_base()


def get_db():
    """
    Dependency to get database session
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """
    Initialize database tables
    """
    Base.metadata.create_all(bind=engine) 