# How to Use the CA Legal Case Analyzer

## Quick Start Guide

### Step 1: Start the Backend Server

Open a terminal and navigate to the backend directory:

```bash
cd backend

# Create and activate virtual environment (first time only)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies (first time only)
pip install -r requirements.txt

# Start the server
uvicorn app.main:app --reload
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

The backend API is now running at `http://localhost:8000`

### Step 2: Start the Frontend

Open a **new terminal window** and navigate to the frontend directory:

```bash
cd frontend

# Install dependencies (first time only)
npm install

# Start the development server
npm run dev
```

You should see:
```
  VITE v5.x.x  ready in xxx ms

  ➜  Local:   http://localhost:5173/
```

### Step 3: Use the Web Interface

1. **Open your browser** and go to: `http://localhost:5173`

2. **Fill out the case information form:**
   - Select the type of harassment
   - Enter the number of incidents
   - Describe each incident (include dates, times, details)
   - Enter how many days ago the most recent incident occurred
   - Check all evidence types you have
   - Answer questions about impact on your life
   - Describe your relationship to the harasser

3. **Click "Analyze My Case"**

4. **Review your results:**
   - Overall assessment (Strong/Moderate/Weak Case)
   - Strength score (0-100)
   - Legal requirements analysis (which requirements are met/not met)
   - Case strengths
   - Areas of concern
   - Recommendations
   - Next steps

5. **Print or save your report** using the "Print Report" button

## Using the API Directly

You can also test the API directly using curl, Postman, or the interactive docs.

### Option 1: Interactive API Documentation

1. Make sure the backend is running
2. Open your browser to: `http://localhost:8000/docs`
3. You'll see Swagger UI with all available endpoints
4. Click on `/v1/analyze` → "Try it out"
5. Fill in the example JSON or modify it
6. Click "Execute" to see the response

### Option 2: Using curl

```bash
curl -X POST "http://localhost:8000/v1/analyze" \
  -H "Content-Type: application/json" \
  -d '{
    "harassment_type": "stalking",
    "num_incidents": 3,
    "incident_descriptions": [
      "Followed me to work on 1/15/2024",
      "Sent unwanted texts on 1/20/2024",
      "Showed up at my home on 2/1/2024"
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
    "emotional_distress_description": "Cannot sleep, anxiety attacks, afraid to leave home",
    "respondent_stopped_after_told": false,
    "escalating_pattern": true
  }'
```

### Option 3: Using Python

```python
import requests

url = "http://localhost:8000/v1/analyze"
data = {
    "harassment_type": "stalking",
    "num_incidents": 3,
    "incident_descriptions": [
        "Followed me to work on 1/15/2024",
        "Sent unwanted texts on 1/20/2024"
    ],
    "most_recent_incident_days_ago": 10,
    "evidence_types": ["text_messages"],
    "has_police_report": True,
    "has_witnesses": True,
    "num_witnesses": 1,
    "has_documentation": True,
    "prior_relationship": "neighbor",
    "physical_violence_occurred": False,
    "threats_made": False,
    "impact_on_daily_life": "moderate",
    "emotional_distress_description": "Some anxiety and sleep issues",
    "respondent_stopped_after_told": False,
    "escalating_pattern": False
}

response = requests.post(url, json=data)
result = response.json()
print(f"Strength Score: {result['strength_score']}")
print(f"Assessment: {result['overall_assessment']}")
```

## Understanding the Results

### Strength Score (0-100)
- **75-100**: Strong Case - Meets legal requirements, proceed with filing
- **60-74**: Moderate-Strong Case - Good case, minor improvements possible
- **50-59**: Moderate Case - Some areas need strengthening
- **35-49**: Weak-Moderate Case - Significant improvements needed
- **0-34**: Weak Case - Strengthen evidence before filing

### Legal Requirements
Each requirement shows:
- ✓ **Met** or ✗ **Not Met** - Whether the requirement is satisfied
- **Confidence %** - How confident the system is in the assessment
- **Reasoning** - Explanation of why it's met/not met
- **Evidence** - What evidence supports this requirement

### Recommendations
The tool provides specific, actionable recommendations based on your case:
- What to do if your case is strong
- How to strengthen a weak case
- When to file vs. when to wait
- What evidence to gather

## Tips for Best Results

1. **Be Specific**: Include dates, times, and detailed descriptions of incidents
2. **Document Everything**: The more evidence you have, the stronger your case
3. **Be Honest**: Accurate information leads to better assessments
4. **Read the Recommendations**: They're tailored to your specific situation
5. **Remember**: This is educational only, not legal advice

## Troubleshooting

### Backend won't start
- Make sure Python 3.9+ is installed: `python3 --version`
- Check that you're in the `backend` directory
- Verify virtual environment is activated
- Try: `pip install -r requirements.txt` again

### Frontend won't start
- Make sure Node.js 18+ is installed: `node --version`
- Check that you're in the `frontend` directory
- Try: `npm install` again
- Delete `node_modules` and reinstall if needed

### Can't connect to API
- Make sure backend is running on port 8000
- Check `frontend/.env` has: `VITE_API_URL=http://localhost:8000/v1`
- Restart frontend after changing `.env`

### CORS errors
- Update `backend/app/core/config.py` to include your frontend URL
- Or set `CORS_ORIGINS` environment variable

## Example Use Cases

### Strong Case Example
- 5+ incidents documented
- Police report filed
- Multiple witnesses
- Recent incidents (within 30 days)
- Threats or violence occurred
- Severe impact on daily life

**Result**: High score (75+), recommendations to file immediately

### Weak Case Example
- Single incident
- No documentation
- Incident occurred 6+ months ago
- No witnesses or police report
- Mild impact

**Result**: Low score (<50), recommendations to gather more evidence first

## Next Steps After Analysis

1. **If your case is strong (70+)**:
   - Review the recommendations
   - Gather all evidence
   - File Form CH-100 at your local court
   - Consider consulting with legal aid for filing assistance

2. **If your case is moderate (50-69)**:
   - Follow recommendations to strengthen evidence
   - Document additional incidents if harassment continues
   - File police report if appropriate
   - Re-assess after gathering more evidence

3. **If your case is weak (<50)**:
   - Do NOT file yet
   - Follow recommendations to strengthen your case
   - Document everything going forward
   - Wait for 2+ incidents before filing
   - Consider consulting with legal aid

## Important Reminders

⚠️ **This tool is for educational purposes only**
⚠️ **This is NOT legal advice**
⚠️ **Cannot predict your specific case outcome**
⚠️ **Always consult with a licensed attorney for legal advice**

For free legal help:
- Legal Aid Foundation of Los Angeles (LAFLA): (213) 801-7991
- LA Law Library: (213) 785-2529
- California Courts Self-Help: courts.ca.gov

