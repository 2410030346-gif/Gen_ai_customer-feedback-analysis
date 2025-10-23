# Customer Feedback Analyser (MVP)

This is a hackathon-ready MVP that ingests customer feedback, stores it in PostgreSQL, runs an AI-driven analysis via the OpenAI API, and shows the results on a simple React dashboard.

## Quickstart (Docker Compose)

1. Ensure Docker and Docker Compose are installed.
2. (Optional) Edit `docker-compose.yml` and replace `OPENAI_API_KEY` with your key, or supply it as an env var:
   ```bash
   export OPENAI_API_KEY=sk-...  # your real key
   docker compose up --build
   ```
3. Open frontend at `http://localhost:5173` and backend at `http://localhost:8000/docs`.

## Local (without Docker)

### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r app/requirements.txt
export DATABASE_URL=postgresql://<user>:<pass>@localhost:5432/feedback_db
export OPENAI_API_KEY=sk-...
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Notes
- The docker-compose file uses a placeholder OpenAI key: `sk-your-key-here`. Replace it before deployment.
- The backend expects CSV files with a `text` column for feedback when using upload.

## License
MIT
