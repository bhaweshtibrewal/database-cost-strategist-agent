# Guards that keep it free

## In the code

- Nothing wakes the database on a timer unless the timer is needed. If it is, state its monthly awake hours with
  `db_headroom.py awake` before merging.
- Close idle connections after a short timeout. Use the provider's pooled or HTTP connection when it has one.
- No keep-alive pings and no frequent health checks that touch the database. Health-check the app, not the data.
- Batch small writes. Ten readings sent once beat ten wakes.
- Cap compute size at the smallest that meets your speed goal. Size multiplies awake hours on most plans.

## An invented example

A hobby weather station posts a reading every 3 minutes. The database sleeps after 5 idle minutes, so it never
sleeps: about 730 billed hours a month. Buffering readings on the device and posting once an hour gives 24 wakes a
day of about 6 minutes each, roughly 73 hours. Same data, a tenth of the bill.

## In operations

- A daily check of every limit (`db_headroom.py headroom limits.json` fed by your dashboards or a usage API) with a
  visible alert at 70 and 90 percent.
- Spend alerts on any account that has a card on file, set to the smallest amount the provider allows.
- A weekly export when the free plan keeps no backups. Test a restore once.

## In accounts

- One account per business or product, on that business's own email, is a clean setup that is easy to hand over.
  Do this only where the provider's terms allow it, and never to stack free plans for one product.
- Never open extra accounts for the same product just to collect more free allowances. Read the provider's terms:
  many forbid it and may throttle or close linked accounts.
- Record every account, its owner email and its plan in one register the day it is opened.
