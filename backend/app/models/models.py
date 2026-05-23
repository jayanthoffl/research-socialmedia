import uuid
from datetime import datetime
from sqlalchemy import Column, String, Float, DateTime, ForeignKey, Integer, Boolean
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from pgvector.sqlalchemy import Vector
from app.db.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    orcid_id = Column(String(50), unique=True, nullable=False)
    full_name = Column(String(255), nullable=False)
    affiliation = Column(String(255))
    career_stage = Column(String(100))
    trust_score = Column(Float, default=1.0)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    works = relationship("Authorship", back_populates="user")
    opportunities = relationship("Opportunity", back_populates="author")

class Work(Base):
    __tablename__ = "works"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    doi = Column(String(100), unique=True)
    title = Column(String, nullable=False)
    abstract = Column(String)
    # The crucial 384-dimensional vector field for semantic search
    abstract_embedding = Column(Vector(384)) 
    work_type = Column(String(50))
    published_date = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)

    authors = relationship("Authorship", back_populates="work")

class Authorship(Base):
    __tablename__ = "authorships"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    work_id = Column(UUID(as_uuid=True), ForeignKey("works.id", ondelete="CASCADE"), primary_key=True)
    is_corresponding = Column(Boolean, default=False)

    user = relationship("User", back_populates="works")
    work = relationship("Work", back_populates="authors")

class Opportunity(Base):
    __tablename__ = "opportunities"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    author_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"))
    title = Column(String(255), nullable=False)
    description = Column(String, nullable=False)
    opportunity_type = Column(String(50))
    requirement_embedding = Column(Vector(384))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    author = relationship("User", back_populates="opportunities")