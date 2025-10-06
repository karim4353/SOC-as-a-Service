import json
from pathlib import Path
p = Path('ti/local_feed.json')
if p.exists():
    print('TI local feed present at', p.resolve())
else:
    print('No TI feed found. Create ti/local_feed.json first.')
