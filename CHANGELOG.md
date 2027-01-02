# Changelog

All notable changes to Database Cost Strategist Agent are listed here. Versions follow semantic versioning.

## v0.5.3

- Fixed: `template` filled in 0 as your use, so a row with only the limit added was called ok. The use is empty now and such a row says NOT READ.
- Fixed: A shortened flag such as `--allow 1000` lost against the number saved in `.crew/`. What you type wins now.
- Fixed: `fit --gb-month` stopped with `error: 'gb'` when you had added a provider with no storage limit. That provider is compared by its other limits now.

## v0.5.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.1

- The page has a new title: "Database Cost Strategist: pick a database you can still afford later". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.0

- New: `db_headroom.py fit` compares ten free database plans with your visits, size, growth and timers: what runs out first, when, what happens then and the first paid month.
- New: `references/free-plans.md` and `references/providers.json`: Neon, Supabase, Turso, Cloudflare D1, Firestore, MongoDB Atlas, Prisma Postgres, Convex, Upstash and Render, each with its link. Read on 31 December 2026.
- Changed: the agent names a product now and gives a first pick from three numbers.
- Removed: `references/choosing-a-store.md`. The way out of each store moved to `references/past-free.md`.

## v0.4.1

- Fixed: `"warn": 70, "alert": 90` never warned, so 99 of 100 GB was ok. 70, 70% and 0.7 now mean the same, and a value that is no share is an error.
- Fixed: `awake` with no timer, visits or held connections said "about 0 billed hours: ok". It now asks how the database wakes. Use `--wakes-per-day 0` when nothing does.
- Fixed: with `--timer-minutes` and `--wakes-per-day` together the visits were dropped. Both are counted now, so your estimate can go up.
- Fixed: a row with no `used` value counted as 0 and ok, and text such as "1,200" crashed the script. Such a row is NOT READ now and the others are still checked.
- Fixed: `headroom` gave exit 0 when limits were missing or rows were unread. It now gives exit 3, and an empty, missing or broken file gives exit 2.
- Fixed: `awake` printed ALERT with exit 0 between 90 and 100 percent. ALERT is exit 1 now, as in `headroom`.
- `SKILL.md` and the README now say what the script does not see.

## v0.4.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `database-cost-strategist-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
