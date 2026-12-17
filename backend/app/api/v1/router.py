from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.workspace import (
    PortfolioProfile, PortfolioSkill, PortfolioExperience, PortfolioProject
)

router = APIRouter()

@router.get("/portfolio/overview")
def get_portfolio_overview(db: Session = Depends(get_db)):
    profile = db.query(PortfolioProfile).first()
    skills = db.query(PortfolioSkill).order_by(PortfolioSkill.sort_order).all()
    experiences = db.query(PortfolioExperience).all()
    projects = db.query(PortfolioProject).all()
    return {
        "profile": {
            "full_name": profile.full_name if profile else "Reth Roth",
            "headline": profile.headline if profile else "",
            "bio": profile.bio if profile else "",
            "location": profile.location if profile else "Phnom Penh, Cambodia",
            "email": profile.email if profile else "rethroth21@gmail.com",
            "phone": profile.phone if profile else "+855 10 335 724",
            "linkedin_url": profile.linkedin_url if profile else "",
            "youtube_url": profile.youtube_url if profile else "",
        },
        "skills": [{"category": s.category, "name": s.name, "proficiency": s.proficiency} for s in skills],
        "experiences": [
            {"item_type": e.item_type, "organization": e.organization, "title": e.title, "period": e.period, "description": e.description}
            for e in experiences
        ],
        "projects": [
            {"title": p.title, "summary": p.summary, "tech_stack": p.tech_stack, "demo_url": p.demo_url}
            for p in projects
        ],
    }
