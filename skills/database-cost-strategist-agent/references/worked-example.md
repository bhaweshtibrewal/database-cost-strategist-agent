# Worked example (invented)

A two-person team runs a habit tracker app with 3,000 users. Data sits on a serverless Postgres free plan. Every
number below is invented; the user read the limits from the provider page on 2 May.

## 1. Awake hours

The code has a health check every 5 minutes. `python3 S/db_headroom.py awake --timer-minutes 5 --idle-suspend 5
--busy-minutes 1 --allowance 190` shows the database never sleeps: about 730 hours a month, far over 190.
Guard: move the health check to the app layer so it does not touch the database. New estimate: 120 hours.

## 2. Headroom

| Limit | Used | Limit | Share |
|---|---|---|---|
| awake hours | 120 | 190 | 63% ok |
| storage | 0.43 GB | 0.5 GB | 86% WARN |

## 3. Past free

Storage at 86 percent. Step for 70 percent: event logs make up 0.2 GB. Move them to a log store with 14 days kept.
New share: 46 percent. The Database Engineer Agent adds an index the logs query used to need.

Growth adds about 0.03 GB a month, so 90 percent comes in about 14 months. Upgrade memo drafted early:

| Option | Billing model | Base price | Cost at 2x | Cost at 10x | Read on |
|---|---|---|---|---|---|
| Plan A | storage plus awake time | 19 a month | 19 | 38 | 2 May |
| Plan B | storage only | 25 a month | 25 | 25 | 2 May |

Pick: plan B at 10x growth, plan A if growth stays low. The owner decides when the time comes.

## 4. Exit plan

SQL dump measured on a copy: 40 seconds. Vendor-specific parts: none beyond one extension.
