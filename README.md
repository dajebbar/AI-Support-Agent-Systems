# AI Support Agent System

Système d'agent de support IA multi-canal avec RAG, règles SLA et escalade humaine.

## Fonctionnalités principales

- **Multi-canal** : Web, Email, WhatsApp
- **RAG intelligent** : Compréhension du contexte et citation des sources
- **Règles & SLA** : Gestion des priorités et escalade automatique
- **Dashboard** : Monitoring en temps réel et logs
- **Handover** : Transfert fluide à un agent humain

## Architecture

```
ai-support-agent/
├── core/                 # Logique métier de l'agent
├── rag/                  # Système de Retrieval Augmented Generation
├── channels/             # Adapteurs pour chaque canal
├── rules/                # Moteur de règles et SLA
├── dashboard/            # Interface de monitoring
├── logs/                 # Stockage des conversations
└── docs/                 # Documentation (playbooks, runbook)
```

## Technologies

- Python 3.11+
- LangChain / LlamaIndex pour le RAG
- FastAPI pour l'API
- React pour le dashboard
- PostgreSQL pour le stockage
- Redis pour le caching

## Installation

```bash
pip install -r requirements.txt
```

## Démarrage

```bash
uvicorn core.api:app --reload
```

## Documentation

- [Playbooks](docs/playbooks.md) - Guide d'utilisation
- [Runbook](docs/runbook.md) - Opérations et maintenance
- [RAG System](docs/rag.md) - Détails techniques