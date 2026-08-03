import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/pos")


engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


Base = declarative_base()

def get_db():
    """
    Yields an active database transactional context session per individual API request threads
    and guarantees automatic pool recycling teardowns when endpoints conclude operations.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
