# Choosing a store per product

Pick by the shape of the workload, then check the free plan fits.

1. **Key-value or simple records, read-heavy, global users:** an edge key-value store or an edge SQLite service.
   Usually billed by operations, so sleeping is not a concern.
2. **Relational data, moderate size, steady traffic:** a managed SQLite or a size-billed Postgres plan. Steady traffic
   is fine when the bill is not tied to awake time.
3. **Relational data with bursts and long quiet gaps:** a serverless Postgres that sleeps. It is free only if the app
   lets it sleep.
4. **Needs built-in sign-in, row access rules, file storage and live updates together:** an all-in-one backend plan.
   Watch the size and user caps.
5. **Vectors for search:** a database extension if you already run that database, or a vector service billed by
   stored and queried dimensions.
6. **Files:** object storage. Watch storage and write operations. Downloads may or may not be free.

Rules of thumb:

- Stay on what the product is already built on unless moving removes a real limit. A rewrite costs more than most bills.
- Fewer providers means fewer logins, fewer limits to watch and fewer surprise emails.
- Keep each vendor behind one small module in your code so you can move later.

## Exit plan per store

Write one line per chosen store so a move later is planned, not a crisis.

| Store type | Export format | Full dump time at today's size | Vendor-specific parts to rebuild |
|---|---|---|---|
| Managed Postgres | SQL dump (`pg_dump`) | minutes for a few GB | auth, row rules, database functions, extensions |
| Managed SQLite | SQLite file or SQL dump | seconds to minutes | replication setup, any HTTP API in use |
| All-in-one backend | SQL dump plus file export | minutes to hours | built-in sign-in, row access rules, live updates, storage rules |
| Object storage | file copy with a sync tool | depends on size and transfer limits | signed URL code, lifecycle rules |

Measure the dump time once on a copy. Write the real number in the plan.
