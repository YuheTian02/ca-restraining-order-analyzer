# CA Legal Case Analyzer - Backend

FastAPI backend for analyzing California civil harassment restraining order cases.

## Setup

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn app.main:app --reload
```

## Project Structure

```
app/
├── main.py                    # FastAPI app entry point
├── api/
│   ├── routes.py              # API endpoints
│   └── schemas.py             # Pydantic request/response models
├── core/
│   ├── analyzer.py            # CaseStrengthAnalyzer (core logic)
│   ├── legal_requirements.py  # Legal rules based on CCP §527.6
│   └── config.py              # Application configuration
└── utils/
    └── helpers.py             # Utility functions
```

## API Endpoints

- `POST /v1/analyze` - Analyze a case
- `GET /v1/requirements` - Get legal requirements info
- `GET /v1/health` - Health check
- `GET /docs` - Interactive API documentation (Swagger UI)

## Testing

```bash
pytest tests/ -v
```

## Environment Variables

Create a `.env` file:

```env
CORS_ORIGINS=http://localhost:5173,http://localhost:3000
DEBUG=False
```

## Deployment

The backend is configured for deployment on Railway or Render:

- `Procfile` - Process file for Railway/Render
- `runtime.txt` - Python version specification

