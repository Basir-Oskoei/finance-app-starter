# PowerShell helper to run backend and frontend
cd backend
python -m venv .venv
. .venv/Scripts/Activate.ps1
pip install -r requirements.txt
copy .env.example .env
python - << 'PY'
from app.utils.sample_data import generate
generate()
PY
start powershell -NoExit -Command "cd ..\backend; . .venv\Scripts\Activate.ps1; uvicorn app.main:app --reload --port 8000"
cd ../frontend
npm install
copy .env.example .env
npm run dev
