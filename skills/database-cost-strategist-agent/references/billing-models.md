# How free database plans bill

Before comparing numbers, sort each provider by what it actually counts. The same app can be free on one model and
blocked in a week on another.

| Model | Counts | Free while | Breaks when |
|---|---|---|---|
| Awake time | hours the database is running, times its size | it sleeps most of the day | anything keeps it awake: timers, health checks, held connections |
| Storage | data size, sometimes files too | data stays small | logs, events or uploads pile up |
| Operations | rows read and written, or requests | queries are lean | a missing index turns one page view into a full table scan |
| Transfer | data sent out | responses are small | large exports or unpaged lists |
| Users | monthly active sign-ins | the audience is small | a launch goes well |
| Projects | how many databases you may keep | you need few | each feature gets its own database |

For each allowance, also write down:

- **Scope:** per database, per project, per organisation or per person. Per-project allowances add up when you split
  products. Per-person allowances do not grow by opening more organisations.
- **Window:** calendar month, billing anniversary or rolling.
- **At the limit:** the service stops, slows, pauses or starts billing. Pausing after a quiet week is common on some
  plans, so a rarely used app may need a wake-up click.
- **Backups:** many free plans keep none. Plan your own export.

Read every one of these from the provider's pricing and terms pages today. They change.
