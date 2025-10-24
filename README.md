Finance App

Personal finance and budgeting web app built with FastAPI (Python), React, and SQLite.

How to run
Backend
cd backend
python -m venv .venv
. .venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
python -m app.utils.sample_data
python -m uvicorn app.main:app --port 8000


Backend runs on http://localhost:8000

Docs available at http://localhost:8000/docs

Frontend
cd frontend
npm install
copy .env.example .env
npm run dev


Frontend runs on http://localhost:5173

Demo login
Email: demo@example.com
Password: password
