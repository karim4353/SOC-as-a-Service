# Architecture

ASCII diagram:

```
[simulator] -> [Filebeat/Logstash] -> [Elasticsearch]
                                    \-> [Logstash enrichments] 
[TI local JSON] -> [Logstash enrich / API enrich]
[UEBA service] <-- scores pulled by SIEM / API
[SOAR executor] -> interacts with API & tickets(Postgres)
```

Multi-tenant model: index per tenant (`events-tenant-{id}-*`) and tenant_id field. Kibana spaces per tenant (demo)

TODO: add SVG diagrams (placeholder in docs/figures).
