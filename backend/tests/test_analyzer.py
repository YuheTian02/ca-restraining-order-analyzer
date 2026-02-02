"""
Unit tests for CaseStrengthAnalyzer
"""

import pytest
from app.core.analyzer import CaseStrengthAnalyzer, CaseInput


def test_strong_case():
    """Test that a strong case scores highly"""
    analyzer = CaseStrengthAnalyzer()
    
    case = CaseInput(
        harassment_type="stalking",
        num_incidents=5,
        incident_descriptions=["Incident 1", "Incident 2", "Incident 3", "Incident 4", "Incident 5"],
        most_recent_incident_days_ago=10,
        evidence_types=["police_report", "text_messages", "witness_statements"],
        has_police_report=True,
        has_witnesses=True,
        num_witnesses=2,
        has_documentation=True,
        prior_relationship="stranger",
        physical_violence_occurred=False,
        threats_made=True,
        impact_on_daily_life="severe",
        emotional_distress_description="Cannot sleep, anxiety attacks, afraid to leave home",
        respondent_stopped_after_told=False,
        escalating_pattern=True
    )
    
    result = analyzer.analyze(case)
    
    assert result['strength_score'] >= 70
    assert result['overall_assessment'] in ["Strong Case", "Moderate-Strong Case"]
    assert len(result['strengths']) > 0


def test_weak_case():
    """Test that a weak case scores lowly"""
    analyzer = CaseStrengthAnalyzer()
    
    case = CaseInput(
        harassment_type="unwanted_contact",
        num_incidents=1,
        incident_descriptions=["One incident"],
        most_recent_incident_days_ago=200,
        evidence_types=[],
        has_police_report=False,
        has_witnesses=False,
        num_witnesses=0,
        has_documentation=False,
        prior_relationship="acquaintance",
        physical_violence_occurred=False,
        threats_made=False,
        impact_on_daily_life="mild",
        emotional_distress_description="Slightly annoyed",
        respondent_stopped_after_told=True,
        escalating_pattern=False
    )
    
    result = analyzer.analyze(case)
    
    assert result['strength_score'] < 50
    assert result['overall_assessment'] in ["Weak Case", "Weak-Moderate Case"]
    assert len(result['weaknesses']) > 0


def test_moderate_case():
    """Test a moderate case"""
    analyzer = CaseStrengthAnalyzer()
    
    case = CaseInput(
        harassment_type="stalking",
        num_incidents=2,
        incident_descriptions=["Incident 1", "Incident 2"],
        most_recent_incident_days_ago=30,
        evidence_types=["text_messages"],
        has_police_report=False,
        has_witnesses=True,
        num_witnesses=1,
        has_documentation=True,
        prior_relationship="neighbor",
        physical_violence_occurred=False,
        threats_made=False,
        impact_on_daily_life="moderate",
        emotional_distress_description="Some anxiety and sleep issues",
        respondent_stopped_after_told=False,
        escalating_pattern=False
    )
    
    result = analyzer.analyze(case)
    
    assert 50 <= result['strength_score'] < 75
    assert result['overall_assessment'] in ["Moderate Case", "Moderate-Strong Case", "Weak-Moderate Case"]


def test_physical_violence_case():
    """Test case with physical violence"""
    analyzer = CaseStrengthAnalyzer()
    
    case = CaseInput(
        harassment_type="unwanted_physical_contact",
        num_incidents=1,
        incident_descriptions=["Physical assault occurred"],
        most_recent_incident_days_ago=5,
        evidence_types=["police_report", "medical_records"],
        has_police_report=True,
        has_witnesses=True,
        num_witnesses=1,
        has_documentation=True,
        prior_relationship="stranger",
        physical_violence_occurred=True,
        threats_made=False,
        impact_on_daily_life="severe",
        emotional_distress_description="Severe trauma, cannot function normally",
        respondent_stopped_after_told=False,
        escalating_pattern=False
    )
    
    result = analyzer.analyze(case)
    
    # Physical violence should score highly
    assert result['strength_score'] >= 60
    assert any(
        req['requirement']['name'] == 'Unlawful Violence' and req['met']
        for req in result['legal_requirements']
    )


def test_course_of_conduct_requirement():
    """Test course of conduct requirement assessment"""
    analyzer = CaseStrengthAnalyzer()
    
    # Single incident should fail course of conduct
    case_single = CaseInput(
        harassment_type="stalking",
        num_incidents=1,
        incident_descriptions=["One incident"],
        most_recent_incident_days_ago=10,
        evidence_types=[],
        has_police_report=False,
        has_witnesses=False,
        num_witnesses=0,
        has_documentation=False,
        prior_relationship="stranger",
        physical_violence_occurred=False,
        threats_made=False,
        impact_on_daily_life="moderate",
        emotional_distress_description="Some distress",
        respondent_stopped_after_told=False,
        escalating_pattern=False
    )
    
    result_single = analyzer.analyze(case_single)
    course_of_conduct = next(
        req for req in result_single['legal_requirements']
        if req['requirement']['name'] == 'Course of Conduct'
    )
    assert course_of_conduct['confidence'] < 0.5
    
    # Multiple incidents should pass
    case_multiple = CaseInput(
        harassment_type="stalking",
        num_incidents=3,
        incident_descriptions=["Incident 1", "Incident 2", "Incident 3"],
        most_recent_incident_days_ago=10,
        evidence_types=[],
        has_police_report=False,
        has_witnesses=False,
        num_witnesses=0,
        has_documentation=False,
        prior_relationship="stranger",
        physical_violence_occurred=False,
        threats_made=False,
        impact_on_daily_life="moderate",
        emotional_distress_description="Some distress",
        respondent_stopped_after_told=False,
        escalating_pattern=False
    )
    
    result_multiple = analyzer.analyze(case_multiple)
    course_of_conduct = next(
        req for req in result_multiple['legal_requirements']
        if req['requirement']['name'] == 'Course of Conduct'
    )
    assert course_of_conduct['confidence'] >= 0.5

