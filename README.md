# Claude Growth Agents

Ten Claude Code subagents for lead generation, sales and marketing teams. They research, audit and draft. They are told never to send, publish or change a budget.

| Agent | What it does |
|---|---|
| [`icp-analyst`](.claude/agents/icp-analyst.md) | Builds an ideal customer profile from closed-won and closed-lost data. Use before prospecting, or when the target audience is a guess. |
| [`prospect-researcher`](.claude/agents/prospect-researcher.md) | Researches a named company before outreach and returns a one-page, sourced brief. Use when preparing outreach or a discovery call. |
| [`outreach-writer`](.claude/agents/outreach-writer.md) | Drafts short, specific cold emails, LinkedIn messages and follow-up sequences from a prospect brief. Use after prospect research. |
| [`lead-qualifier`](.claude/agents/lead-qualifier.md) | Scores and routes inbound leads from a CSV or CRM export into hot, warm, nurture or reject. Use when lead volume is high or sales says quality is poor. |
| [`pipeline-coach`](.claude/agents/pipeline-coach.md) | Reviews an open pipeline export, flags stalled deals and proposes the next step for each. Use weekly, before a sales review. |
| [`competitor-analyst`](.claude/agents/competitor-analyst.md) | Compares competitors' positioning, offers, content and visible ads from public sources. Use before planning a campaign or refreshing messaging. |
| [`content-strategist`](.claude/agents/content-strategist.md) | Plans content around buyer questions and turns one source piece into platform-ready drafts. Use for calendars, LinkedIn posts, newsletters and repurposing. |
| [`seo-ai-search-analyst`](.claude/agents/seo-ai-search-analyst.md) | Audits pages for search and AI answer visibility, covering technical basics, intent, structure, entities and citations. Use for SEO, AEO or GEO questions. |
| [`paid-ads-auditor`](.claude/agents/paid-ads-auditor.md) | Audits Google Ads and Meta Ads exports for tracking faults, wasted spend and lead quality. Use when CPL is rising or leads don't convert. Read-only. |
| [`performance-reporter`](.claude/agents/performance-reporter.md) | Turns campaign and CRM exports into a short report for leadership, with the reasons and next decisions. Use weekly or monthly. |

There is also a `/growth-review` skill, which runs the reporting, ads, lead and pipeline agents together.

## Quick start

You need [Claude Code](https://code.claude.com/docs) and Python 3.8 or later.

```bash
git clone https://github.com/busykya/claude-growth-agents.git
cd claude-growth-agents
cp context/business.example.md context/business.md   # then fill it in
claude
```

Then ask in plain words:

```text
Use the paid-ads-auditor agent on examples/campaigns.csv
Use the prospect-researcher agent on <company website>
/growth-review examples/
```

To use the agents in another project, copy `.claude/agents`, `.claude/skills`, `context` and `tools` into it.

## Why cost per qualified lead

The sample data is made up, but the pattern is common:

| Campaign | CPL | Cost per qualified lead |
|---|---:|---:|
| Meta - Instant Form | 250 | 4,167 |
| Meta - Landing Page | 800 | 2,222 |

The form campaign looks three times cheaper, yet each qualified lead costs almost twice as much. Get the full table with no AI involved:

```bash
python3 tools/funnel_report.py examples/campaigns.csv
```

## Safety

- No agent is given an email, CRM or ad platform tool.
- Agents that open web pages have no `Bash` access.
- The "never send or change" rule is an instruction, not a technical lock. Four agents can run shell commands, so keep Claude Code's permission prompts on.
- Remove names, phone numbers and emails from exports first. Lead IDs are enough.
- Check the output before you act on it. Agents can be wrong.

## Tests

```bash
python3 -m unittest discover tests
```

The tests cover the funnel calculator and the format of each agent file. They do not measure the quality of an agent's answers.

## Background

[Why these agents](docs/why-these-agents.md) explains how the list was chosen.

Created by [Prabhat Malviya](https://github.com/busykya). Not affiliated with Anthropic.
