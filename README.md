# LMPC Scan

A web prototype for reviewing declarations on packaged goods. Upload a label or explore a sample to see how fields such as net quantity, retail price and manufacturer details affect the results. The dashboard tracks inspections and the backend generates PDF reports.

## Run locally

Use Python 3.11 and Node.js 22.12 or newer. In a fresh Python virtual environment, start the API from the repository root.

```sh
cd backend
python -m pip install fastapi uvicorn python-multipart "pydantic>=2" pillow reportlab pytest
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Open a second terminal at the repository root.

```sh
cd frontend
npm install
npm run dev
```

Visit [localhost:3000](http://localhost:3000). Vite forwards API and static file requests to FastAPI. The [storage layer](backend/database.py) uses SQLite.

## Understanding results

Sample scans use predefined declarations. For Gemini analysis, install `google-genai` in the backend environment and set `GEMINI_API_KEY` before starting the API. Images may then be sent to Google for processing. Use non-sensitive test data.

When the key is missing or the service fails, the [image analyzer](backend/ai_engine.py) falls back to heuristics. Check each extracted field against the label. The report demonstrates the implemented rules and cannot certify legal compliance.

## Test the rules

From `backend/`, run `python -m pytest tests/test_rules_engine.py`. Compare the [test cases](backend/tests/test_rules_engine.py) with the [rule definitions](backend/rules_engine.py) to see which declarations the app evaluates.
