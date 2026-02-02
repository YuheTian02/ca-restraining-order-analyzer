# CA Legal Case Analyzer

A rule-based expert system to help California residents assess their civil harassment restraining order case strength before hiring expensive lawyers. Based on California Code of Civil Procedure §527.6.

## 🎯 Project Overview

This tool provides transparent, honest assessment of restraining order cases by evaluating them against actual California legal requirements. Unlike typical "legal tech" tools that prioritize engagement over honesty, this system:

- ✅ Cites actual California statutes (CCP §527.6)
- ✅ Provides transparent reasoning for each assessment
- ✅ Identifies both strengths and weaknesses
- ✅ Offers actionable recommendations to strengthen weak cases
- ✅ Includes clear disclaimers (NOT legal advice)

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                       USER INTERFACE                        │
│              (React + TypeScript + TailwindCSS)             │
└─────────────────────────────────────────────────────────────┘
                            ↕ HTTP/JSON
┌─────────────────────────────────────────────────────────────┐
│                      REST API LAYER                         │
│                  (FastAPI + Python 3.9+)                    │
└─────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────┐
│                    BUSINESS LOGIC LAYER                     │
│         CaseStrengthAnalyzer + LegalRequirements            │
└─────────────────────────────────────────────────────────────┘
```

## 📁 Project Structure

```
ca-legal-analyzer/
├── backend/
│   ├── app/
│   │   ├── main.py                    # FastAPI app entry point
│   │   ├── api/
│   │   │   ├── routes.py              # API endpoints
│   │   │   └── schemas.py             # Pydantic models
│   │   ├── core/
│   │   │   ├── analyzer.py            # CaseStrengthAnalyzer class
│   │   │   ├── legal_requirements.py  # Legal rules & requirements
│   │   │   └── config.py              # App configuration
│   │   └── utils/
│   │       └── helpers.py             # Utility functions
│   ├── tests/
│   │   ├── test_analyzer.py           # Unit tests for analyzer
│   │   └── test_api.py                # API endpoint tests
│   └── requirements.txt               # Python dependencies
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── InputForm.tsx          # Multi-step case input form
│   │   │   └── ResultsDisplay.tsx     # Show analysis results
│   │   ├── services/
│   │   │   └── api.ts                 # API client functions
│   │   ├── App.tsx
│   │   └── main.tsx
│   └── package.json
│
└── README.md
```

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- Node.js 18+
- npm or yarn

### Backend Setup

```bash
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`
- API docs: `http://localhost:8000/docs`
- Health check: `http://localhost:8000/v1/health`

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

The frontend will be available at `http://localhost:5173`

### Environment Variables

**Backend** (create `backend/.env`):
```env
CORS_ORIGINS=http://localhost:5173,http://localhost:3000
DEBUG=False
```

**Frontend** (create `frontend/.env`):
```env
VITE_API_URL=http://localhost:8000/v1
```

## 🧪 Testing

### Backend Tests

```bash
cd backend
pytest tests/ -v
```

### Run All Tests

```bash
# Backend
cd backend && pytest

# Frontend (if you add tests)
cd frontend && npm test
```

## 📚 API Documentation

### Endpoints

#### POST `/v1/analyze`
Analyze a civil harassment restraining order case.

**Request Body:**
```json
{
  "harassment_type": "stalking",
  "num_incidents": 5,
  "incident_descriptions": ["Incident 1", "Incident 2"],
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
}
```

**Response:**
```json
{
  "overall_assessment": "Strong Case",
  "strength_score": 78.5,
  "evidence_score": 65.0,
  "legal_requirements": [...],
  "strengths": [...],
  "weaknesses": [...],
  "recommendations": [...],
  "next_steps": [...],
  "case_summary": "..."
}
```

#### GET `/v1/requirements`
Get information about legal requirements.

#### GET `/v1/health`
Health check endpoint.

See full API documentation at `http://localhost:8000/docs` when the server is running.

## 📖 Legal Foundation

This tool is based on **California Code of Civil Procedure §527.6**, which defines the requirements for civil harassment restraining orders.

### Key Requirements (Course of Conduct Path):

1. **Course of Conduct** - Pattern of behavior (usually 2+ incidents)
2. **Knowing and Willful** - Deliberate, not accidental
3. **Directed at Specific Person** - Targeted harassment
4. **Seriously Alarms** - Beyond trivial annoyance
5. **No Legitimate Purpose** - Not lawful business activity
6. **Reasonable Person Distress** - Objective test
7. **Actual Distress** - Subjective test

**Alternative Paths:**
- Unlawful Violence (physical harm)
- Credible Threat of Violence

**Burden of Proof:** Clear and convincing evidence (higher than typical civil cases)

## ⚠️ Important Disclaimers

- **This tool is for educational purposes only**
- **This is NOT legal advice**
- **The assessment cannot predict your specific case outcome**
- **Judges have discretion, and each case is unique**
- **For legal advice, consult with a licensed California attorney**

## 🛠️ Technology Stack

### Backend
- Python 3.9+
- FastAPI (REST API framework)
- Pydantic (Data validation)
- Uvicorn (ASGI server)

### Frontend
- React 18+
- TypeScript
- Vite (Build tool)
- TailwindCSS (Styling)
- React Hook Form (Form management)
- Axios (HTTP client)

## 📝 License

This project is open source and available for educational purposes.

## 🤝 Contributing

This is a demonstration project. For improvements or issues, please open an issue or submit a pull request.

## 📧 Contact

For questions about this tool, please note that this is an educational project and does not provide legal advice.

---

**Remember:** This tool helps you understand legal requirements, but it cannot replace professional legal advice. Always consult with a licensed attorney for your specific situation.

