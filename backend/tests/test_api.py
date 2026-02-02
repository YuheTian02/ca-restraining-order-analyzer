"""
API endpoint tests
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    """Test health check endpoint"""
    response = client.get("/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"


def test_get_requirements():
    """Test requirements endpoint"""
    response = client.get("/v1/requirements")
    assert response.status_code == 200
    data = response.json()
    assert "requirements" in data
    assert len(data["requirements"]) > 0
    assert "burden_of_proof" in data


def test_analyze_case():
    """Test case analysis endpoint"""
    case_data = {
        "harassment_type": "stalking",
        "num_incidents": 3,
        "incident_descriptions": [
            "Followed me to work on 1/15/2024",
            "Sent unwanted texts on 1/20/2024",
            "Showed up at my home on 2/1/2024"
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
    
    response = client.post("/v1/analyze", json=case_data)
    assert response.status_code == 200
    data = response.json()
    
    assert "strength_score" in data
    assert "overall_assessment" in data
    assert "legal_requirements" in data
    assert "recommendations" in data
    assert isinstance(data["strength_score"], (int, float))
    assert 0 <= data["strength_score"] <= 100


def test_analyze_case_invalid_data():
    """Test case analysis with invalid data"""
    invalid_data = {
        "harassment_type": "invalid_type",
        "num_incidents": -1,  # Invalid: must be >= 1
    }
    
    response = client.post("/v1/analyze", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_root_endpoint():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "docs" in data

