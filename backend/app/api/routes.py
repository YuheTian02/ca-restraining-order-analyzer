"""
API routes for case analysis
"""

from fastapi import APIRouter, HTTPException
from app.api.schemas import CaseInputRequest, AnalysisResponse
from app.core.analyzer import CaseStrengthAnalyzer, CaseInput

router = APIRouter()
analyzer = CaseStrengthAnalyzer()


@router.post("/analyze", response_model=AnalysisResponse)
async def analyze_case(case_input: CaseInputRequest):
    """
    Analyze a civil harassment restraining order case.
    
    Returns comprehensive assessment based on CCP §527.6 requirements.
    """
    try:
        # Convert Pydantic model to dataclass
        case_data = CaseInput(
            harassment_type=case_input.harassment_type.value,
            num_incidents=case_input.num_incidents,
            incident_descriptions=case_input.incident_descriptions,
            most_recent_incident_days_ago=case_input.most_recent_incident_days_ago,
            evidence_types=case_input.evidence_types,
            has_police_report=case_input.has_police_report,
            has_witnesses=case_input.has_witnesses,
            num_witnesses=case_input.num_witnesses,
            has_documentation=case_input.has_documentation,
            prior_relationship=case_input.prior_relationship,
            physical_violence_occurred=case_input.physical_violence_occurred,
            threats_made=case_input.threats_made,
            impact_on_daily_life=case_input.impact_on_daily_life.value,
            emotional_distress_description=case_input.emotional_distress_description,
            respondent_stopped_after_told=case_input.respondent_stopped_after_told,
            escalating_pattern=case_input.escalating_pattern
        )
        
        # Run analysis
        result = analyzer.analyze(case_data)
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/requirements")
async def get_legal_requirements():
    """
    Get information about legal requirements for CA civil harassment restraining orders.
    """
    from app.core.legal_requirements import LEGAL_REQUIREMENTS
    
    return {
        "requirements": [
            {
                "name": req.name,
                "statute": req.statute_citation,
                "description": req.description,
                "weight": req.weight,
                "required": req.required
            }
            for req in LEGAL_REQUIREMENTS.values()
        ],
        "burden_of_proof": "Clear and convincing evidence",
        "standard_explanation": "Higher than 'preponderance of evidence' (51%) used in typical civil cases. Must be substantially more likely than not."
    }


@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "version": "1.0.0"
    }

