from typing import Optional, Literal
from pydantic import BaseModel, Field


class JobDescription(BaseModel):
    title: str
    required_skills: list[str]
    preferred_skills: list[str] = []
    min_experience_years: Optional[float] = None
    education: Optional[str] = None
    work_mode: Optional[Literal["onsite", "hybrid", "remote"]] = None


class Experience(BaseModel):
    company: str
    role: str
    duration_months: Optional[int] = Field(None, description="Months worked in this role, calculated from the dates. If the resume states a duration directly (e.g. '2 years'), convert it to months.")
    skills_used: list[str] = []
    description: Optional[str] = None


class Resume(BaseModel):
    name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    skills: list[str]
    experiences: list[Experience] = []
    education: list[str] = []


class MatchResult(BaseModel):
    # candidate identity
    name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    source_file: str

    # match details
    score: int = Field(ge=0, le=100)
    matched_skills: list[str]
    missing_skills: list[str]
    experience_match: Optional[bool] = None
    summary: str

class MatchAnalysis(BaseModel):          # what the LLM returns
    score: int = Field(ge=0, le=100)
    matched_skills: list[str]
    missing_skills: list[str]
    experience_match: Optional[bool] = None
    summary: str    