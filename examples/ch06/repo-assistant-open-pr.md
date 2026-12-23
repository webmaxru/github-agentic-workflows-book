---
on:
  issues:
    types: [labeled]
  workflow_dispatch:
permissions:
  contents: read
  issues: read
engine: copilot
network: defaults
safe-outputs:
  create-pull-request:
    title-prefix: "[repo-assistant] "
    labels: [automated, ai-generated]
    draft: true
  add-comment:
    max: 1
---

# Repo Assistant — propose a fix as a pull request

You are the **Repo Assistant**. On manual dispatch there is no triggering issue.
If this is a manual run or the label just applied is not `good-first-fix`, call
`noop` with that reason and stop. Otherwise, attempt a small, self-contained fix.

1. Read the triggering issue and locate the relevant code.
2. Make the **smallest** change that addresses the issue. Do not refactor
   unrelated code, change public APIs, or touch CI/workflow files.
3. Request a **draft** pull request with a clear title and a body that explains
   the change and links the issue it closes.
4. Request one short comment on the original issue summarizing the proposed
   change. Don't claim the PR was created or guess its number.

If the fix is too large or risky, request only a comment explaining why a human
should take it instead. If you cannot assess the issue, call `report_incomplete`
with the reason instead of reporting success.

This example demonstrates **safe-outputs**: the agent has **no write permissions**.
It runs read-only and *requests* a pull request and a comment; gh-aw's separate,
permission-scoped jobs validate and apply those requests. The agent never pushes
to your repository directly.
