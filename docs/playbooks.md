# Playbooks

## Overview

This document provides step‑by‑step playbooks for configuring, deploying, and operating the AI Support Agent System.

## 1. Initial Setup

1. **Clone the repository**
   ```bash
   git clone <repo-url>
   cd AI-Support-Agent-System
   ```
2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure environment variables**
   - `OPENAI_API_KEY` (or your chosen LLM provider)
   - `TWILIO_AUTH_TOKEN` / `TWILIO_SID` for WhatsApp integration
   - `SMTP_PASSWORD` for email handling
   - `KNOWLEDGE_BASE_PATH` – path to your knowledge‑base files

## 2. Knowledge‑Base Ingestion

```bash
python rag/ingest.py --source-dir $KNOWLEDGE_BASE_PATH
```

- The script reads all `.txt`/`.md` files, creates embeddings with `get_embedding`, and stores them in the vector DB.
- Citations are retained via the `source` field.

## 3. Running the Service

```bash
uvicorn core.agent:app --host 0.0.0.0 --port 8000
```

- The API exposes:
  - `POST /process` – internal endpoint for routing messages.
  - Channel webhooks (`/webhook`, `/email-webhook`, `/whatsapp-webhook`).
  - Dashboard API (`/metrics`, `/logs`).

## 4. Monitoring & Dashboard

- Point your browser at `http://localhost:8000/dashboard` (or configure a reverse proxy).
- Key metrics:
  - Avg. response time per channel
  - SLA breach count
  - Escalation rate
  - CSAT score (if integrated)

## 5. Escalation & Handover

- SLA violations trigger `initiate_handover` in `rules/policy_engine.py`.
- Connect this function to your ticketing system (e.g., Zendesk, Freshdesk) by implementing the appropriate API call.
- Verify handovers via the dashboard “Escalations” view.

## 6. Updating the Model / Prompt

1. Adjust the prompt in `core/prompt.py` (if you have a separate prompt file).
2. Reload the service to pick up changes.

## 7. Maintenance

- **Re‑ingest KB** – when the knowledge base changes:
  ```bash
  python rag/ingest.py --source-dir $KNOWLEDGE_BASE_PATH --reset
  ```
- **Backup vector DB** – copy `vector_db.pkl` (or your DB files) nightly.
- **Rotate credentials** – update environment variables and restart the service.

---

*These playbooks are versioned alongside the code. Keep them in sync with any architectural changes.*