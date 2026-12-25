# Claude Marketing Agents: 10 Claude Code Agents for Ads, SEO and Lead Generation

![Claude Marketing Agents: ads, SEO, content and lead generation](docs/assets/banner.png)

[![Tests](https://github.com/busykya/claude-marketing-agents/actions/workflows/test.yml/badge.svg)](https://github.com/busykya/claude-marketing-agents/actions/workflows/test.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Free **Claude Code agents for marketing teams**. Audit Google Ads and Meta Ads, improve SEO and AI search visibility, score leads, research prospects, plan content and write reports. They research, audit and draft. You make the decisions.

[Install](#install) · [Agents](#the-agents) · [Examples](#examples) · [Safety](#safety) · [FAQ](#faq) · [Website](https://busykya.github.io/claude-marketing-agents/)

## Install

You need [Claude Code](https://code.claude.com/docs) and Python 3.8 or later. Inside Claude Code, run:

```text
/plugin marketplace add busykya/claude-marketing-agents
/plugin install growth-agents@busykya-marketing
```

Then tell the agents about your business, once:

```text
/growth-agents:business-setup
```

To try it from a copy instead:

```bash
git clone https://github.com/busykya/claude-marketing-agents.git
claude --plugin-dir ./claude-marketing-agents
```

## The agents

### Google Ads, Meta Ads and reporting

| Agent | What it does |
|---|---|
| [`paid-ads-auditor`](agents/paid-ads-auditor.md) | Audits Google Ads and Meta Ads exports for tracking faults, wasted spend and poor lead quality |
| [`performance-reporter`](agents/performance-reporter.md) | Turns campaign and CRM exports into a short leadership report |

### SEO, AI search and content

| Agent | What it does |
|---|---|
| [`seo-ai-search-analyst`](agents/seo-ai-search-analyst.md) | Checks pages for SEO, AEO and GEO: intent, structure, entities and citations |
| [`content-strategist`](agents/content-strategist.md) | Plans a content calendar and adapts one piece for LinkedIn, newsletters and video |
| [`competitor-analyst`](agents/competitor-analyst.md) | Compares competitor positioning, offers and visible ads from public sources |

### Lead generation and sales

| Agent | What it does |
|---|---|
| [`icp-analyst`](agents/icp-analyst.md) | Builds an ideal customer profile from won and lost deals |
| [`prospect-researcher`](agents/prospect-researcher.md) | Writes a sourced one-page company brief before outreach |
| [`outreach-writer`](agents/outreach-writer.md) | Drafts cold emails, LinkedIn messages and follow-ups |
| [`lead-qualifier`](agents/lead-qualifier.md) | Scores leads as hot, warm, nurture or reject |
| [`pipeline-coach`](agents/pipeline-coach.md) | Flags stalled deals and suggests the next step |

There are two skills as well: `/growth-agents:business-setup` saves your business details, and `/growth-agents:growth-review` runs the reporting, ads, lead and pipeline agents together.

## Examples

```text
Use the paid-ads-auditor agent on campaigns.csv and find wasted spend
Use the seo-ai-search-analyst agent on https://example.com/pricing
Use the lead-qualifier agent on leads.csv and list the first 10 to call
Use the prospect-researcher agent on <company website>
```

## Why cost per qualified lead, not CPL

The sample data is made up, but the pattern is common:

| Campaign | CPL | Cost per qualified lead |
|---|---:|---:|
| Meta - Instant Form | 250 | 4,167 |
| Meta - Landing Page | 800 | 2,222 |

The form campaign looks three times cheaper, yet each qualified lead costs almost twice as much. You can get this table without any AI:

```bash
python3 tools/funnel_report.py examples/campaigns.csv
```

## Safety

- No agent is given an email, CRM or ad platform tool.
- Agents that open web pages have no `Bash` access.
- "Never send or change" is an instruction, not a technical lock. Four agents can run shell commands, so keep Claude Code's permission prompts on.
- Remove names, phone numbers and emails from exports first. Lead IDs are enough.
- Agents can be wrong. Check the output before you act on it.

## FAQ

**Are these agents free?**
Yes. The code is under the MIT licence. You need your own access to Claude Code, which has its own cost.

**Do they connect to Google Ads or Meta Ads?**
No. You export a CSV and the agent reads it. Nothing in your account can be changed.

**Do they work without coding?**
You need to run a few commands to install them. After that you ask in plain language.

**How is this different from a prompt list?**
Each agent has one job, a fixed method, limited tools and a set output, so you don't paste a long prompt each time.

**Can they send emails or publish posts?**
They are told not to, and they are given no email or publishing tool. They draft, and you decide.

## Tests

`python3 -m unittest discover tests` covers the funnel calculator, agent files and plugin manifests. It does not measure the quality of an agent's answers.

## Contributing and background

See [CONTRIBUTING](CONTRIBUTING.md), the [changelog](CHANGELOG.md) and [why these agents were chosen](docs/why-these-agents.md).

## More free tools

See the rest of the [free marketing tools](https://www.brandmanthan.com/free-marketing-tools/) from [BrandManthan](https://www.brandmanthan.com/), a digital marketing consultancy in Mumbai.

## Author

Created by [Prabhat Malviya](https://www.linkedin.com/in/digitalprabhat/), a digital marketer in Mumbai, India. [MIT licence](LICENSE). Not affiliated with Anthropic.
