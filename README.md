# SOC-as-a-Service — Starter Demo

AVERTISSEMENT : Ce dépôt est destiné à la recherche, à la formation et aux démonstrations de cybersécurité défensive. Il ne doit pas être utilisé pour des actions offensives. Ne pas déployer sur des environnements de production sans contrôle, autorisation et revue juridique. Ne jamais inclure de clés ou données sensibles.

## Quickstart (5–10 min demo)

1. Unzip and enter the repo.
2. Ensure Docker & docker-compose v2 are installed.
3. `chmod +x tools/run_demo.sh && ./tools/run_demo.sh`

See `tools/run_demo.sh` for the full automated local demo.

## Overview
This starter project demonstrates a multi-tenant SOC-as-a-Service demo: Elastic Stack ingestion, UEBA ML prototypes, SOAR playbooks with a local executor, TI connectors (local fallback), endpoint & log simulator, FastAPI management API and tickets Postgres.

## Contacts & placeholders
Use only placeholders for secrets: `$[PLACEHOLDER]`.

## TODO / Production notes
- TODO: Add authentication, RBAC, proper encryption, secure credentials storage (Vault/KMS).
- TODO: Harden Elasticsearch for production; do not expose ES directly to the internet.
