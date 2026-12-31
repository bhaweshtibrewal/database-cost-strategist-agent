# Ten free database plans, side by side

Read on 31 December 2026 on each provider's own page (the link in the first column). The numbers for the sums are in
`providers.json`. Open the link again before you decide: free plans change without a letter to you.

| Provider | Free | When nobody comes | At the limit | Backups | First paid step |
|---|---|---|---|---|---|
| [Neon](https://neon.com/docs/introduction/plans.md) | 100 compute hours a month, 1 GB stored, 5 GB sent out a month | sleeps after 5 minutes, wakes by itself | hours or transfer used up: the database stops until next month, even a dump fails. Storage full: writes fail | go back up to 6 hours, one manual snapshot | Launch: by use, no base price |
| [Supabase](https://supabase.com/pricing) | 0.5 GB stored, 5 GB sent out a month, 50,000 users a month | PAUSED after 7 quiet days, a person has to press restore (possible for 1 year) | a warning and a time of grace, once. Then requests are refused (402) or the database is read-only | none on the free plan | Pro: 25 USD a month |
| [Turso](https://turso.tech/pricing) | 5 GB stored, 500 million rows read a month, 10 million rows written a month | no pause found on the page | queries fail with BLOCKED until next month | go back 1 day | Developer: 5.99 USD a month |
| [Cloudflare D1](https://developers.cloudflare.com/d1/platform/pricing/) | 5 million rows read a day, 100,000 rows written a day, 0.5 GB stored | no sleep and no pause | queries fail until 00:00 UTC. Storage full: no new rows | go back 7 days | Workers Paid: 5 USD a month |
| [Firestore](https://firebase.google.com/docs/firestore/pricing) | 50,000 documents read a day, 20,000 documents written a day, 1.07 GB stored | no sleep and no pause | without a card the product stops. With a card the bill starts by itself | none without billing | pay as you go: depends on the place |
| [MongoDB Atlas](https://www.mongodb.com/docs/atlas/reference/free-shared-limitations/) | 0.5 GB stored, 10 GB sent out a week | paused after 30 days with no connection. Export first: a very old one may not come back | slowed down: also above 100 operations a second. Indexes count as storage | only as a private preview | Flex: 8 to 30 USD a month |
| [Prisma Postgres](https://www.prisma.io/pricing) | 200,000 queries a month, 2 GB stored | no pause found on the page | no billing on the free plan. What happens to queries is not stated on the page | go back 12 hours, no daily backup | Starter: 10 USD a month |
| [Convex](https://docs.convex.dev/production/state/limits) | 1 million function calls a month, 0.5 GB stored | no pause found on the page | new writes may fail | by hand, kept 7 days | Starter: by use, no base price |
| [Upstash Redis](https://upstash.com/pricing/redis) | 500,000 queries a month, 0.25 GB stored, 10 GB sent out a month | DELETED after about 30 days without a request. Mails come on day 15 and 22 | commands return an error | one is taken before a quiet database is deleted | pay as you go: by use, no base price |
| [Render Postgres](https://render.com/docs/free) | 1 GB stored | EXPIRES 30 days after you create it, deleted 14 days later. For a trial, not for customers | it ends with the date, not with your use | none, and no export by the provider | smallest: 6 USD a month |

## What the table hides

- **"Rows read" are rows looked at, not rows shown.** A list of 20 from a table of 5,000 without an index costs 5,000
  ([Cloudflare says so in its own example](https://developers.cloudflare.com/d1/platform/pricing/)). One index often saves the plan.
  An index also counts as one more row written.
- **Neon's 100 compute hours are 400 clock hours at the smallest size** (0.25). A month has about 730. A health check every 5 minutes
  keeps it awake and uses 183. So does a server that holds its connections open.
- **Supabase counts activity, not visits.** A small app with a few real queries a week can still be paused.
- **Supabase's 500 MB is a billing limit, 8 GB is the disk of the paid plan.** Going over 500 MB does not by itself
  switch the database to read-only: [that depends on the disk](https://supabase.com/docs/guides/platform/database-size). The plan
  limit works through a warning first.
- **Turso belongs to Supabase now** (its own pricing page says so). Ask what that means before a new project depends on it.
- **Not stated on the pages we read:** a pause rule at Turso, Convex and Prisma. Nor what Prisma does to queries over the limit.

## Pick in four lines

1. You already have one that is "ok" in the run: stay. A move costs more than most bills.
2. A normal web app with SQL, few visits, no timer: a Postgres that sleeps. With a timer or an open pool: one that does not count hours.
3. Sign-in, file storage and live updates from one place: Supabase or Firebase. Plan the pause or the card.
4. On Cloudflare Workers already: D1. Not on Workers: do not move there for a database.

A free plan is fine for a start. As soon as customers pay, the first paid step is cheaper than one lost day: write its price down today.
