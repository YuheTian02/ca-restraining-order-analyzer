"""
Legal Requirements for California Civil Harassment Restraining Orders
Based on California Code of Civil Procedure §527.6
"""

from dataclasses import dataclass
from typing import Dict, List
from enum import Enum


class RequirementType(str, Enum):
    """Types of legal requirements"""
    COURSE_OF_CONDUCT = "course_of_conduct"
    KNOWING_AND_WILLFUL = "knowing_and_willful"
    DIRECTED_AT_SPECIFIC_PERSON = "directed_at_specific_person"
    SERIOUSLY_ALARMS = "seriously_alarms"
    NO_LEGITIMATE_PURPOSE = "no_legitimate_purpose"
    REASONABLE_PERSON_DISTRESS = "reasonable_person_distress"
    ACTUAL_DISTRESS = "actual_distress"
    UNLAWFUL_VIOLENCE = "unlawful_violence"
    CREDIBLE_THREAT = "credible_threat"


@dataclass
class LegalRequirement:
    """Represents a legal requirement for a restraining order"""
    name: str
    statute_citation: str
    description: str
    weight: float  # 0.0 to 1.0, how much this requirement contributes to overall score
    required: bool  # Whether this requirement must be met
    requirement_type: RequirementType


# Define all legal requirements based on CCP §527.6
LEGAL_REQUIREMENTS: Dict[str, LegalRequirement] = {
    "course_of_conduct": LegalRequirement(
        name="Course of Conduct",
        statute_citation="CCP §527.6(b)(3)",
        description="Pattern of behavior composed of a series of acts over time, not just a single incident",
        weight=0.30,
        required=True,
        requirement_type=RequirementType.COURSE_OF_CONDUCT
    ),
    "knowing_and_willful": LegalRequirement(
        name="Knowing and Willful",
        statute_citation="CCP §527.6(b)(3)",
        description="The harassment must be deliberate and intentional, not accidental",
        weight=0.10,
        required=True,
        requirement_type=RequirementType.KNOWING_AND_WILLFUL
    ),
    "directed_at_specific_person": LegalRequirement(
        name="Directed at Specific Person",
        statute_citation="CCP §527.6(b)(3)",
        description="The harassment must be targeted at a specific individual, not general conduct",
        weight=0.10,
        required=True,
        requirement_type=RequirementType.DIRECTED_AT_SPECIFIC_PERSON
    ),
    "seriously_alarms": LegalRequirement(
        name="Seriously Alarms, Annoys, or Harasses",
        statute_citation="CCP §527.6(b)(3)",
        description="The conduct must go beyond trivial annoyance to serious alarm or harassment",
        weight=0.15,
        required=True,
        requirement_type=RequirementType.SERIOUSLY_ALARMS
    ),
    "no_legitimate_purpose": LegalRequirement(
        name="No Legitimate Purpose",
        statute_citation="CCP §527.6(b)(3)",
        description="The conduct must serve no legitimate purpose (not lawful business activity)",
        weight=0.10,
        required=True,
        requirement_type=RequirementType.NO_LEGITIMATE_PURPOSE
    ),
    "reasonable_person_distress": LegalRequirement(
        name="Would Cause Reasonable Person Substantial Emotional Distress",
        statute_citation="CCP §527.6(b)(3)",
        description="Objective test: would a reasonable person experience substantial emotional distress?",
        weight=0.15,
        required=True,
        requirement_type=RequirementType.REASONABLE_PERSON_DISTRESS
    ),
    "actual_distress": LegalRequirement(
        name="Actually Causes Substantial Emotional Distress",
        statute_citation="CCP §527.6(b)(3)",
        description="Subjective test: the petitioner must actually experience substantial emotional distress",
        weight=0.20,
        required=True,
        requirement_type=RequirementType.ACTUAL_DISTRESS
    ),
    "unlawful_violence": LegalRequirement(
        name="Unlawful Violence",
        statute_citation="CCP §527.6(b)(1)",
        description="Physical harm or attempt to cause physical harm",
        weight=0.40,
        required=False,  # Alternative to course of conduct
        requirement_type=RequirementType.UNLAWFUL_VIOLENCE
    ),
    "credible_threat": LegalRequirement(
        name="Credible Threat of Violence",
        statute_citation="CCP §527.6(b)(2)",
        description="Statement that would place a reasonable person in fear, with apparent ability to carry out",
        weight=0.35,
        required=False,  # Alternative to course of conduct
        requirement_type=RequirementType.CREDIBLE_THREAT
    ),
}

# Burden of proof standard
BURDEN_OF_PROOF = "Clear and convincing evidence"
BURDEN_EXPLANATION = (
    "Higher than 'preponderance of evidence' (51%) used in typical civil cases. "
    "Must be substantially more likely than not that the harassment occurred."
)

