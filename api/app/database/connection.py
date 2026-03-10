from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import settings
from sqlalchemy.pool import QueuePool

engine = create_engine(
    settings.DATABASE_URL, echo=True, pool_size=5, max_overflow=10, pool_pre_ping=True
)

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

session = SessionLocal()

Base = declarative_base()
