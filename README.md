<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Database Cost Strategist Agent: See which free database lasts for your app and what the first paid month costs. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Database Cost Strategist: pick a database you can still afford later

AI agent skill for any AI assistant or agent.

<h3>See which free database lasts for your app and what the first paid month costs.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/database-cost-strategist-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of db_headroom.py: four free Postgres plans compared for one small app, with what runs out first and the next price." width="100%"></picture></p>

</div>

**Database Cost Strategist Agent** (job title: Database Cost Strategist) is a free, open-source AI agent skill. It picks where each app keeps its data so it stays inside free plans: sorts providers by how they bill, checks headroom against your own limits and lists the guards that stop surprise bills. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>The timer that keeps it awake</h3>

<img align="right" src="assets/row-1.svg" alt="The timer that keeps it awake: a captured run" width="470">

A check every 5 minutes can use up a month of free hours. You see it before you deploy.

<br clear="all">

<h3>Every limit against your numbers</h3>

<img align="right" src="assets/row-2.svg" alt="Every limit against your numbers: a captured run" width="470">

Each limit shows its share used and turns to a warning before it turns to an alert.

<br clear="all">

<h3>A step ready before you need it</h3>

<img align="right" src="assets/row-3.svg" alt="A step ready before you need it: quoted from the worked example" width="470">

At 86 percent it finds what fills the space and shows the share after a move.

<br clear="all">

<h3>Upgrade options priced at 10 times</h3>

<img align="right" src="assets/row-4.svg" alt="Upgrade options priced at 10 times: quoted from the worked example" width="470">

The memo compares plans at today's size, double and ten times, so the pick holds as you grow.

<br clear="all">

**What it won't do:** bills across all cloud services (use the [Cloud Cost Controller Agent](https://github.com/bhaweshtibrewal/cloud-cost-controller-agent)) or schema and query work (use the [Database Engineer Agent](https://github.com/bhaweshtibrewal/database-engineer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

**"Free" until when, and what happens that day?** Each provider counts something else: hours awake, rows looked at, queries. Give it
your visits, your size and your timers:

```text
$ python3 scripts/db_headroom.py fit --visits-day 60 --gb 0.35 --gb-month 0.02 --timer-minutes 5 --kind postgres
[     WARN] Supabase (postgres): storage GB at 70%, storage full in 8 months
            quiet: PAUSED after 7 quiet days, a person has to press restore (possible for 1 year)
            next step Pro: about 25.00 USD a month
[TOO SMALL] Neon (postgres): compute hours at 183%, storage full in 32 months
            next step Launch: about 19.48 USD a month
```

Shortened. Without the health check every 5 minutes the same app uses 40% of Neon's free hours: one line of code, 19 dollars a month.
Ten providers, each with its link, read on 31 December 2026. Plans change: open the link of your pick before you decide. It sees
only what you type: not peaks, tax or other apps in the same account.

1. **Which one.** Ten free plans against your visits, size, growth and timers: what runs out first and when.
2. **That day.** Stopped, paused, slowed, deleted or billed: what each provider does at the limit and after a quiet month.
3. **The next price.** The first paid step for your numbers, today and at ten times the size.
4. **Awake hours.** What a timer or an open connection does to a plan that counts hours.
5. **Your own limits file.** ok, WARN or ALERT for each limit you filled in.
6. **The way out.** How to take the data with you, tried before you need it.

It writes a pick with its reasons and a list of changes. It never upgrades, never adds a card and never opens an account.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/database-cost-strategist-agent
cd database-cost-strategist-agent/examples
python3 ../skills/database-cost-strategist-agent/scripts/db_headroom.py fit --visits-day 60 --gb 0.35 --gb-month 0.02 --timer-minutes 5 --kind postgres | grep -E "^\[|quiet|next step"
python3 ../skills/database-cost-strategist-agent/scripts/db_headroom.py awake --timer-minutes 5 --idle-suspend 5 --busy-minutes 1 --allowance 150
python3 ../skills/database-cost-strategist-agent/scripts/db_headroom.py headroom limits.json
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/database-cost-strategist-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only database-cost-strategist-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste or point at, before any question. Then the skill reads `.crew/profile.md` (shared
by every crew member) and `.crew/database-cost-strategist-agent.md` if they exist, asks at most 3 short questions with defaults and offers to
save the answers: visits a day, the size today and anything that touches the database on a timer. Skip any question, or say "reconfigure" later. No secrets are
stored, only environment variable names.

## How it works

1. The skill is one folder: `skills/database-cost-strategist-agent/SKILL.md` plus 6 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown, one data file and one Python script (standard library, no network). No binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent facts, numbers or quotes. No free limit from memory: from the file with its date or from the page today.
- "Free" always comes with "until" and "then".
- Never plan a customer's data on a plan that ends by date or has no backup without saying so.
- Upgrading, a card on file and a new account are the user's decision.
- Never suggest extra accounts to collect more free plans for one product. Many terms forbid it.
- Stay on what they have unless a real limit is in the way.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Which free database should this app use?"
- "Our free database stopped answering mid-month. Find out why."
- "Will adding a job every 10 minutes push us past the free plan?"
- "Neon or Supabase for a small booking app?"
- "We are at 85 percent of the free storage cap. What now?"

## Example prompts

```text
Which free database fits my app? About 60 visits a day, 0.35 GB, grows slowly, Next.js. There is a health check every 5 minutes.
Look at this repo, find everything that touches the database on a timer and tell me if our free plan survives it.
Our storage is at 86 percent of the free cap. What do I move out first and what does the next step cost?
```

```text
Our storage is at 86 percent of the free cap. Plan the next step and draft the upgrade memo with costs at 2x and 10x.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Database Cost Strategist Agent is one folder in the open Agent Skills format (`skills/database-cost-strategist-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/database-cost-strategist-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install database-cost-strategist-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/database-cost-strategist-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only database-cost-strategist-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/database-cost-strategist-agent
mkdir -p ~/.agents/skills && cp -R database-cost-strategist-agent/skills/database-cost-strategist-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Database Cost Strategist Agent?

Database Cost Strategist Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It picks where each app keeps its data so it stays inside free plans: sorts providers by how they bill, checks headroom against your own limits and lists the guards that stop surprise bills.

### Does Database Cost Strategist Agent work with my AI assistant?

Yes. Database Cost Strategist Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Database Cost Strategist Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Database Cost Strategist Agent installed?

Run `npx skills add bhaweshtibrewal/database-cost-strategist-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Database Cost Strategist Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install database-cost-strategist-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/database-cost-strategist-agent
/plugin install database-cost-strategist-agent@database-cost-strategist-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/database-cost-strategist-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/database-cost-strategist-agent
cp -R database-cost-strategist-agent/skills/database-cost-strategist-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/database-cost-strategist-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/database-cost-strategist-agent/SKILL.md          the workflow (Agent Skills format)
skills/database-cost-strategist-agent/references/       tables, templates and the worked example
skills/database-cost-strategist-agent/scripts/          the scripts the skill runs
examples/                         files to try the scripts on
tests/                            plain-assert tests (python3 tests/run_all.py)
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/database-cost-strategist-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

<details>
<summary><b>More</b></summary>

## What the script does not see

`fit` assumes one app in the account, visits spread over the day and the limits of 31 December 2026.
`db_headroom.py`: It never connects to your database: hours are an estimate from the numbers you type.
It does not check that used and limit are in the same unit, or that the limit is still what the provider's page says.

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/database-cost-strategist-agent/issues/new?template=agent-got-it-wrong.yml&agent=Database%20Cost%20Strategist%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/database-cost-strategist-agent/edit/main/skills/database-cost-strategist-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Database Cost Strategist Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
