CREATE TABLE tickets(id SERIAL PRIMARY KEY, title TEXT, desc TEXT, tenant_id TEXT, created TIMESTAMP DEFAULT now());
