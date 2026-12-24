---
name: growth-review
description: Runs a weekly growth review by chaining the reporter, ads auditor, lead qualifier and pipeline coach over exports in a folder. Use for a weekly or monthly marketing and sales review.
---

Review the exports in the folder the user names (for a demo, use `${CLAUDE_PLUGIN_ROOT}/examples`).

1. List the files and say what each one covers. Skip any step whose input is missing, and say so.
2. Delegate to `performance-reporter` and `paid-ads-auditor` for campaign data, `lead-qualifier` for lead lists and `pipeline-coach` for deal exports. They can run at the same time.
3. Check that the agents agree on shared numbers. If they don't, go back to the source file.
4. Write one page: result, biggest leak, three actions with owners, and decisions needed.

Do not send the report or change any account.
