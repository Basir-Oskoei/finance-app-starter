#!/usr/bin/env bash
set -e
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python -m app.utils.sample_data
uvicorn app.main:app --reload --port 8000 &
cd ../frontend
npm install
cp .env.example .env
npm run dev
