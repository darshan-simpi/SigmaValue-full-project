# Mini Real Estate Analysis Chatbot (React + Django)

## Quick start

### Backend
```bash
cd backend
python -m venv .venv
# windows
.venv\\Scripts\\activate
pip install -r requirements.txt
# copy .env.example to .env and set SECRET_KEY and OPENAI_API_KEY if you want LLM summaries
python manage.py migrate
python manage.py runserver 8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

Open the frontend URL shown by Vite (usually http://localhost:5173) and ensure backend is running at http://127.0.0.1:8000

## API
- POST `/api/analyze/` (form-data)
  - `query`: text
  - `file`: optional Excel (.xlsx)

Response: `{ summary, chart, table }`

## Notes
- If you want the nicer LLM summary, set OPENAI_API_KEY in `backend/.env` and restart the backend.
- The sample data is included at `backend/sample_data/real_estate_sample.xlsx`.
