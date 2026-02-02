"""
Pydantic schemas for API request/response models
"""

from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum


class HarassmentTypeEnum(str, Enum):
    STALKING = "stalking"
    THREATS = "threats"
    UNWANTED_CONTACT = "unwanted_contact"
    UNWANTED_PHYSICAL_CONTACT = "unwanted_physical_contact"
    CYBERSTALKING = "cyberstalking"
    OTHER = "other"


class ImpactLevel(str, Enum):
    SEVERE = "severe"
    MODERATE = "moderate"
    MILD = "mild"


class CaseInputRequest(BaseModel):
    """Request model for case analysis"""
    harassment_type: HarassmentTypeEnum
    num_incidents: int = Field(ge=1, description="Number of harassment incidents")
    incident_descriptions: List[str] = Field(min_items=1, max_items=20)
    most_recent_incident_days_ago: int = Field(ge=0, le=3650)
    
    evidence_types: List[str]
    has_police_report: bool
    has_witnesses: bool
    num_witnesses: int = Field(ge=0)
    has_documentation: bool
    
    prior_relationship: str
    physical_violence_occurred: bool
    threats_made: bool
    impact_on_daily_life: ImpactLevel
    emotional_distress_description: str
    
    respondent_stopped_after_told: bool
    escalating_pattern: bool
    
    class Config:
        schema_extra = {
            "example": {
                "harassment_type": "stalking",
                "num_incidents": 5,
                "incident_descriptions": [
                    "Followed me to work on 1/15/2024",
                    "Sent 50+ unwanted texts on 1/20/2024"
                ],
                "most_recent_incident_days_ago": 10,
                "evidence_types": ["text_messages", "photos_videos"],
                "has_police_report": True,
                "has_witnesses": True,
                "num_witnesses": 2,
                "has_documentation": True,
                "prior_relationship": "neighbor",
                "physical_violence_occurred": False,
                "threats_made": True,
                "impact_on_daily_life": "severe",
                "emotional_distress_description": "Cannot sleep, anxiety attacks",
                "respondent_stopped_after_told": False,
                "escalating_pattern": True
            }
        }


class RequirementResponse(BaseModel):
    name: str
    citation: str
    description: str
    met: bool
    confidence: float
    reasoning: str
    evidence: List[str]


class AnalysisResponse(BaseModel):
    overall_assessment: str
    strength_score: float
    evidence_score: float
    legal_requirements: List[dict]
    strengths: List[dict]
    weaknesses: List[dict]
    recommendations: List[str]
    next_steps: List[dict]
    case_summary: str

