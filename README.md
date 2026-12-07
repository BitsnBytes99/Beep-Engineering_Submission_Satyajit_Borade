# JobFeed

A Python + FastAPI job feed that cleans [data/jobs.json](data/jobs.json) (325 fictional posts), filters fresher-friendly roles, exposes a JSON search API, and serves a mobile-first UI.

## Setup

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
pip install pytest
python -m pytest -q
```

## Run Locally

```bash
uvicorn app:app --reload --port 8000
```

Open `http://127.0.0.1:8000/` for the mobile-first UI.

## API Examples

- `GET /jobs` — fresher jobs sorted newest first
- `GET /jobs?city=Pune` — filter by normalized city (`Bangalore` / `Bengaluru`, `Delhi` / `New Delhi`, etc.)
- `GET /jobs?q=analyst` — case-insensitive role substring search
- `GET /jobs?city=Pune&q=analyst` — combined city + role filters
- `GET /jobs?fresher_only=false` — include all experience levels

```bash
curl "http://127.0.0.1:8000/jobs?city=Pune&q=analyst"
```

## Deployment

Works on platforms such as Render, Railway, or Fly.io with no database or extra build step:

- **Build command:** `pip install -r requirements.txt`
- **Start command:** `uvicorn app:app --host 0.0.0.0 --port $PORT`
- **Live:** `https://beep-engineering-submission-satyajit.onrender.com/`

<img width="1211" height="532" alt="Screenshot 2026-12-07 154929" src="https://github.com/user-attachments/assets/2d017dde-db17-42b8-8832-a91a65a2ec40" />
<img width="1268" height="652" alt="image" src="https://github.com/user-attachments/assets/565dd645-500c-45af-9f6d-b6f1c63f1963" />
<img width="1275" height="641" alt="image" src="https://github.com/user-attachments/assets/a2da64cd-63d4-4252-a1bc-b0737e72e3b7" />



