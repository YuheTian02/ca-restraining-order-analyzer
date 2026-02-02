# API Documentation

## Base URL

Development: `http://localhost:8000/v1`
Production: `https://your-api-domain.com/v1`

## Endpoints

### POST `/v1/analyze`

Analyze a civil harassment restraining order case.

#### Request Body

```json
{
  "harassment_type": "stalking" | "threats" | "unwanted_contact" | "unwanted_physical_contact" | "cyberstalking" | "other",
  "num_incidents": 1-20,
  "incident_descriptions": ["string"],
  "most_recent_incident_days_ago": 0-3650,
  "evidence_types": ["text_messages", "emails", "voicemails", "social_media", "photos_videos", "witness_statements", "medical_records", "security_footage"],
  "has_police_report": boolean,
  "has_witnesses": boolean,
  "num_witnesses": 0+,
  "has_documentation": boolean,
  "prior_relationship": "stranger" | "neighbor" | "coworker" | "acquaintance" | "former_friend" | "roommate" | "other",
  "physical_violence_occurred": boolean,
  "threats_made": boolean,
  "impact_on_daily_life": "severe" | "moderate" | "mild",
  "emotional_distress_description": "string",
  "respondent_stopped_after_told": boolean,
  "escalating_pattern": boolean
}
```

#### Response (200 OK)

```json
{
  "overall_assessment": "Strong Case" | "Moderate-Strong Case" | "Moderate Case" | "Weak-Moderate Case" | "Weak Case",
  "strength_score": 0.0-100.0,
  "evidence_score": 0.0-100.0,
  "legal_requirements": [
    {
      "requirement": {
        "name": "string",
        "citation": "string",
        "description": "string",
        "weight": 0.0-1.0,
        "required": boolean
      },
      "met": boolean,
      "confidence": 0.0-1.0,
      "reasoning": "string",
      "evidence": ["string"]
    }
  ],
  "strengths": [
    {
      "factor": "string",
      "evidence": ["string"],
      "explanation": "string"
    }
  ],
  "weaknesses": [
    {
      "concern": "string",
      "reason": "string",
      "mitigation": "string"
    }
  ],
  "recommendations": ["string"],
  "next_steps": [
    {
      "step": 1,
      "action": "string",
      "details": "string",
      "timeline": "string"
    }
  ],
  "case_summary": "string"
}
```

#### Example Request

```bash
curl -X POST "http://localhost:8000/v1/analyze" \
  -H "Content-Type: application/json" \
  -d '{
    "harassment_type": "stalking",
    "num_incidents": 5,
    "incident_descriptions": [
      "Followed me to work on 1/15/2024",
      "Sent 50+ unwanted texts on 1/20/2024"
    ],
    "most_recent_incident_days_ago": 10,
    "evidence_types": ["text_messages", "photos_videos"],
    "has_police_report": true,
    "has_witnesses": true,
    "num_witnesses": 2,
    "has_documentation": true,
    "prior_relationship": "neighbor",
    "physical_violence_occurred": false,
    "threats_made": true,
    "impact_on_daily_life": "severe",
    "emotional_distress_description": "Cannot sleep, anxiety attacks",
    "respondent_stopped_after_told": false,
    "escalating_pattern": true
  }'
```

### GET `/v1/requirements`

Get information about legal requirements for CA civil harassment restraining orders.

#### Response (200 OK)

```json
{
  "requirements": [
    {
      "name": "string",
      "statute": "string",
      "description": "string",
      "weight": 0.0-1.0,
      "required": boolean
    }
  ],
  "burden_of_proof": "Clear and convincing evidence",
  "standard_explanation": "string"
}
```

### GET `/v1/health`

Health check endpoint.

#### Response (200 OK)

```json
{
  "status": "healthy",
  "version": "1.0.0"
}
```

## Error Responses

### 422 Validation Error

```json
{
  "detail": [
    {
      "loc": ["body", "field_name"],
      "msg": "error message",
      "type": "value_error"
    }
  ]
}
```

### 500 Internal Server Error

```json
{
  "detail": "Error message"
}
```

## Interactive Documentation

When the server is running, visit `http://localhost:8000/docs` for interactive Swagger UI documentation.

