from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3, os
app = FastAPI()
DB = os.getenv('TICKETS_DB','/data/tickets.db')

class Ticket(BaseModel):
    title: str
    desc: str

@app.on_event('startup')
def startup():
    os.makedirs('/data', exist_ok=True)
    conn = sqlite3.connect(DB)
    conn.execute('CREATE TABLE IF NOT EXISTS tickets(id INTEGER PRIMARY KEY, title TEXT, desc TEXT)')
    conn.commit(); conn.close()

@app.post('/tickets')
def create_ticket(t: Ticket):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute('INSERT INTO tickets(title,desc) VALUES (?,?)',(t.title,t.desc))
    conn.commit(); nid = cur.lastrowid; conn.close()
    return {'ticket_id': nid}

@app.get('/alerts')
def list_alerts():
    return {'alerts': []}

@app.get('/health')
def health():
    return {'status':'ok'}
