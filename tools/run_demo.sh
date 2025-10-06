#!/usr/bin/env bash
set -e
echo 'Validating Docker availability...'
if ! docker --version >/dev/null 2>&1; then echo 'Docker not found. Install Docker.'; exit 1; fi
cd infrastructure
echo 'Starting docker-compose (may pull images)...'
docker compose up -d
sleep 5
python3 ../tools/seed_ti.py
echo 'Demo started. Kibana: http://localhost:5601  API: http://localhost:8000'
echo 'Import dashboards: Kibana -> Management -> Saved Objects -> Import dashboard/import/'
