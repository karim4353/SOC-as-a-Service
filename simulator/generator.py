#!/usr/bin/env python3
import argparse, time, json, random
from datetime import datetime

def gen_event(tenant='tenant-1'):
    ev = {
        'tenant_id': tenant,
        'timestamp': datetime.utcnow().isoformat()+'Z',
        'host': 'host-'+str(random.randint(1,10)),
        'user': 'user'+str(random.randint(1,5)),
        'src_ip': '198.51.100.'+str(random.randint(1,250)),
        'event_type': random.choice(['login','file_access','http','dns']),
        'message': 'Simulated event'
    }
    return ev

if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--scenario', default='simulator/scenarios/normal.yaml')
    parser.add_argument('--rate', type=float, default=1.0)
    args = parser.parse_args()
    print('Starting simulator for', args.scenario)
    try:
        while True:
            print(json.dumps(gen_event()))
            time.sleep(1.0/args.rate)
    except KeyboardInterrupt:
        pass
