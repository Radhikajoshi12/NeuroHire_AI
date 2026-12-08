
from typing import Literal
from pydantic import BaseModel, Field, ConfigDict


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class SkillEvidence(StrictModel):
    name: str
    evidence: str
    source: Literal[
        "Resume", "Project", "Experience",
        "Education", "Certification", "Other"
    ] = "Resume"


class ExperienceEvidence(StrictModel):
    title: str
    evidence: str


class CandidateProfile(StrictModel):
    headline: str
    summary: str
    skills: list[SkillEvidence] = Field(default_factory=list)
    experience_evidence: list[ExperienceEvidence] = Field(
        default_factory=list
    )


class JobRequirement(StrictModel):
    name: str
    importance: int = Field(ge=1, le=5)
    category: str
    context: str


class JobProfile(StrictModel):
    role_title: str
    role_summary: str
    requirements: list[JobRequirement] = Field(default_factory=list)


class RequirementAssessment(StrictModel):
    requirement: str
    assessment: str
    candidate_evidence: str = ""
    gap_or_next_step: str = ""


class MatchAnalysis(StrictModel):
    matched: list[RequirementAssessment] = Field(default_factory=list)
    partial: list[RequirementAssessment] = Field(default_factory=list)
    missing: list[RequirementAssessment] = Field(default_factory=list)
    strengths: list[str] = Field(default_factory=list)
    development_priorities: list[str] = Field(default_factory=list)


class InterviewQuestion(StrictModel):
    question: str
    topic: str
    difficulty: Literal[
        "Foundational", "Intermediate", "Advanced"
    ]
    question_type: str
    evaluation_points: list[str] = Field(default_factory=list)
    follow_up: str = ""


class InterviewSet(StrictModel):
    questions: list[InterviewQuestion] = Field(default_factory=list)


class Recommendations(StrictModel):
    actions: list[str] = Field(default_factory=list)
