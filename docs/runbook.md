# Runbook – Operations & Troubleshooting

## Architecture Overview

- **API**: FastAPI (`core.agent`)
- **RAG**: Custom embeddings + vector DB (`rag.embeddings`)
- **Channels**: Web / Email / WhatsApp (`channels/`)
- **SLA**: Policy engine (`rules.policy_engine`)
- **Dashboard**: FastAPI + charting (`dashboard/dashboard_backend`)
- **Logs**: JSON log store (`logs/log_storage`)

## Common Operations

### 1. Start / Stop Service

```bash
# Start
uvicorn core.agent:app --host 0.0.0.0 --port 8000

# Stop
# CTRL‑C in terminal
```

### 2. Back‑ups

```bash
# Vector DB (SQLite‑based or pickle)
cp rag/vector_db.sqlite rag/vector_db.sqlite.backup_$(date +%Y%m%d)

# Log archive
python -c "from logs.log_storage import LogStorage; l=LogStorage(); l.save_log({'action':'backup'})"
```

### 3. Rotate Credentials

1. Update env vars (`OPENAI_API_KEY`, `TWILIO_AUTH_TOKEN`, etc.)
2. Restart service.

### 4. Knowledge‑Base Refresh

```bash
python rag/ingest.py --source-dir $KB_PATH --reset
```

---

## Incident Response

### High SLA Breach Count

1. Check channel-specific response times in `/metrics`.
2. If RAG retrieval is slow, review `rag/embeddings.py` batch‑size and caching.
3. If the LLM provider is throttling, add exponential back‑off or queue retries.

### Escalation Flood

1. Inspect `rules/policy_engine.py` thresholds.
2. Confirm that `initiate_handover` is correctly dispatching to your ticketing system.
3. Review recent logs for patterns (`python -c "from logs.log_storage import LogStorage; l=LogStorage(); print(l.get_logs(50))"`).

### Dashboard Unreachable

1. Ensure `dashboard/dashboard_backend.py` is running on its port.
2. Check firewall rules or reverse‑proxy config.

---

## Integrations

### Connect to your CRM / Ticketing System

Implement `initiate_handover` in `rules/policy_engine.py`:

```python
import requests

def initiate_handover(customer_id: str):
    url = "https://your-crm.example.com/api/tickets"
    payload = {"customer_id": customer_id, "type": "escalation"}
    requests.post(url, json=payload, headers={"Authorization": "Bearer $CRM_TOKEN"})
```

### Add a New Channel

1. Create a handler in `channels/` (e.g., `telegram.py`).
2. Add a POST endpoint that extracts `message`, `channel`, `customer_id`.
3. Call `process_message` in `core.agent`.

---

## Monitoring

- **Metrics**: `GET /metrics`
- **Logs**: `GET /logs`
- **SLA breaches**: alert on `escalations` field.
- **Embedding latency**: instrument `get_embedding` in `rag/embeddings.py`.

---

*Keep this runbook updated whenever you add a new integration, channel, or change SLA thresholds.*