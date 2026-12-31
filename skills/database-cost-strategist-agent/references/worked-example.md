# Worked example 1: which database, and why the timer decides

Invented: Lena builds a booking page for dance teachers. 60 visits a day, 0.35 GB, growing 0.02 GB a month. She has read "Neon is
free" and "Supabase is free". Her server has a health check that asks the database every 5 minutes. Both runs are real, shortened
to the first and the price line.

```text
$ python3 scripts/db_headroom.py fit --visits-day 60 --gb 0.35 --gb-month 0.02 --kind postgres --timer-minutes 5
Your app: 60 visits a day, 52,966 queries, 2,118,624 rows read a month, 0.35 GB
[       ok] Prisma Postgres (postgres): queries at 26%
            next step Starter: about 10.00 USD a month
[     WARN] Supabase (postgres): storage GB at 70%, storage full in 8 months
            next step Pro: about 25.00 USD a month
[TOO SMALL] Neon (postgres): compute hours at 183%, storage full in 32 months
            next step Launch: about 19.48 USD a month
[     ENDS] Render Postgres (postgres): storage GB at 35%, storage full in 32 months
            next step smallest: about 6.11 USD a month
```

**The same app when the health check asks the server and not the database:**

```text
Your app: 60 visits a day, 9,132 queries, 365,280 rows read a month, 0.35 GB
[       ok] Neon (postgres): compute hours at 40%, storage full in 32 months
            next step Launch: about 4.40 USD a month
[       ok] Prisma Postgres (postgres): storage GB at 18%
            next step Starter: about 10.00 USD a month
[     WARN] Supabase (postgres): storage GB at 70%, storage full in 8 months
            next step Pro: about 25.00 USD a month
[     ENDS] Render Postgres (postgres): storage GB at 35%, storage full in 32 months
            next step smallest: about 6.11 USD a month
```

**What the agent says.** "Change one line and Neon goes from 183% to 40% of its free hours. That line is worth about 19 dollars a month.
Supabase holds for 8 more months. But it pauses after a quiet week. August is quiet for dance teachers. Render ends after
30 days, so not that one. My pick: Neon, and move the health check. If you must keep the check: Prisma Postgres, 12 hours of history
and no daily backup. In both cases a weekly `pg_dump` to your own disk. Please open the Neon link before you start: I read the page on
31 December 2026."

# Worked example 2: past free (invented)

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
New share: 46 percent. The Database Engineer Agent drops an index only the logs query needed.

Growth adds about 0.03 GB a month, so 90 percent comes in about 7 months. Upgrade memo drafted early:

| Option | Billing model | Base price | Cost at 2x | Cost at 10x | Read on |
|---|---|---|---|---|---|
| Plan A | storage plus awake time | 19 a month | 19 | 38 | 2 May |
| Plan B | storage only | 25 a month | 25 | 25 | 2 May |

Pick: plan B at 10x growth, plan A if growth stays low. The owner decides when the time comes.

## 4. Exit plan

SQL dump measured on a copy: 40 seconds. Vendor-specific parts: none beyond one extension.
