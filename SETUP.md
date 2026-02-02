# Quick Setup Guide

## Prerequisites

- Python 3.9 or higher
- Node.js 18 or higher
- npm or yarn

## Step-by-Step Setup

### 1. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file (optional, for custom CORS settings)
# Copy .env.example to .env and modify if needed

# Run the server
uvicorn app.main:app --reload
```

The backend will be available at `http://localhost:8000`
- API Documentation: `http://localhost:8000/docs`
- Health Check: `http://localhost:8000/v1/health`

### 2. Frontend Setup

Open a new terminal window:

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Create .env file (optional)
# Copy .env.example to .env and set VITE_API_URL if backend is on different port

# Run development server
npm run dev
```

The frontend will be available at `http://localhost:5173`

### 3. Testing

#### Backend Tests

```bash
cd backend
pytest tests/ -v
```

#### Test Individual Test Files

```bash
# Test analyzer logic
pytest tests/test_analyzer.py -v

# Test API endpoints
pytest tests/test_api.py -v
```

## Troubleshooting

### Backend Issues

**Problem:** `ModuleNotFoundError: No module named 'app'`
- **Solution:** Make sure you're in the `backend` directory when running uvicorn, or use: `uvicorn app.main:app --reload` from the backend directory

**Problem:** Port 8000 already in use
- **Solution:** Use a different port: `uvicorn app.main:app --reload --port 8001`

### Frontend Issues

**Problem:** Cannot connect to API
- **Solution:** Check that backend is running and update `VITE_API_URL` in `frontend/.env`

**Problem:** `npm install` fails
- **Solution:** Try deleting `node_modules` and `package-lock.json`, then run `npm install` again

### CORS Issues

If you see CORS errors, update `backend/app/core/config.py` or set `CORS_ORIGINS` environment variable:

```bash
export CORS_ORIGINS=http://localhost:5173,http://localhost:3000
```

## Production Build

### Backend

The backend is ready for deployment on Railway, Render, or similar platforms. The `Procfile` and `runtime.txt` are already configured.

### Frontend

```bash
cd frontend
npm run build
```

The built files will be in `frontend/dist/` and can be deployed to Vercel, Netlify, or any static hosting service.

## Next Steps

1. Read the main [README.md](README.md) for project overview
2. Check [docs/API_DOCUMENTATION.md](docs/API_DOCUMENTATION.md) for API details
3. Review [docs/LEGAL_BASIS.md](docs/LEGAL_BASIS.md) for legal foundation

