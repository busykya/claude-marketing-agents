---
name: business-setup
description: Asks a few questions about the business and saves the answers to context/business.md, which every marketing agent reads first. Use once before running the agents, or when the business details change.
---

1. If `context/business.md` exists, read it and ask only about gaps or changes.
2. Otherwise use the headings in `${CLAUDE_PLUGIN_ROOT}/context/business.example.md`.
3. Ask up to four questions at a time. Accept "don't know" and record it as Unknown.
4. Show the finished file and save it to `context/business.md` in the user's project once they agree.
5. If the project uses Git, suggest adding the file to `.gitignore`.

Never fill a gap with a guess, and never store passwords, keys or customer details.
