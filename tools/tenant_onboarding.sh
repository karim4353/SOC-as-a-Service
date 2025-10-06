#!/usr/bin/env bash
TENANT_ID=$1
if [ -z "$TENANT_ID" ]; then echo 'Usage: tenant_onboarding.sh <tenant_id>'; exit 1; fi
echo "Onboarding $TENANT_ID (demo): create index patterns, set tenant config (TODO)"
