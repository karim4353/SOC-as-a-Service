#!/usr/bin/env python3
"""Minimal SOAR executor: runs YAML playbooks against simulated actions."""
import yaml, requests, argparse, time
from pathlib import Path

def load_playbook(path):
    return yaml.safe_load(Path(path).read_text())

def run_playbook(path, api_url='http://api:8000'):
    pb = load_playbook(path)
    print('Running playbook', pb.get('name'))
    for step in pb.get('steps',[]):
        print('Executing step', step['id'], 'action', step['action'])
        if step['action']=='create_ticket':
            try:
                r = requests.post(f'{api_url}/tickets', json={'title':'Auto-ticket','desc':'From playbook'})
                print('Ticket response', r.status_code)
            except Exception as e:
                print('Ticket creation failed (simulated)', e)
        time.sleep(0.5)

if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('playbook')
    args = parser.parse_args()
    run_playbook(args.playbook)
