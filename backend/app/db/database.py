from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# This matches the credentials in your docker-compose.yml
SQLALCHEMY_DATABASE_URL = "postgresql://admin:local_password@localhost:5432/commons_graph"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency function to use in our FastAPI routes
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()