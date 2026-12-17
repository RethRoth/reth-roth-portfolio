import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, Text, Integer, Boolean, DateTime, JSON
from app.core.database import Base

def uid() -> str:
    return str(uuid.uuid4())

class User(Base):
    __tablename__ = "users"
    id = Column(String(36), primary_key=True, default=uid)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    full_name = Column(String(120), nullable=False)
    role = Column(String(32), default="admin")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

class PortfolioProfile(Base):
    __tablename__ = "portfolio_profile"
    id = Column(String(36), primary_key=True, default=uid)
    full_name = Column(String(120), nullable=False)
    headline = Column(String(255), nullable=False)
    bio = Column(Text, nullable=False)
    location = Column(String(120), default="Phnom Penh, Cambodia")
    email = Column(String(255), default="rethroth21@gmail.com")
    phone = Column(String(64), default="+855 10 335 724")
    linkedin_url = Column(String(255), default="https://www.linkedin.com/in/reth-roth-it")
    youtube_url = Column(String(255), default="https://www.youtube.com/@rethroth")

class PortfolioSkill(Base):
    __tablename__ = "portfolio_skills"
    id = Column(String(36), primary_key=True, default=uid)
    category = Column(String(120), nullable=False)
    name = Column(String(255), nullable=False)
    proficiency = Column(Integer, default=90)
    sort_order = Column(Integer, default=0)

class PortfolioExperience(Base):
    __tablename__ = "portfolio_experience"
    id = Column(String(36), primary_key=True, default=uid)
    item_type = Column(String(32), nullable=False) # work | education | certification
    organization = Column(String(255), nullable=False)
    title = Column(String(255), nullable=False)
    period = Column(String(120), nullable=False)
    description = Column(Text, nullable=False)

class PortfolioProject(Base):
    __tablename__ = "portfolio_projects"
    id = Column(String(36), primary_key=True, default=uid)
    title = Column(String(255), nullable=False)
    summary = Column(Text, nullable=False)
    tech_stack = Column(JSON, default=list)
    demo_url = Column(String(255), default="")
