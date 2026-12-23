---
on:
  push:
    branches: [main]
    paths: ["src/**", "lib/**"]
  schedule: weekly
  workflow_dispatch:
permissions:
  contents: read
engine: copilot
network:
  allowed:
    - defaults
    - github
tools:
  github:
    toolsets: [repos]
  edit:
safe-outputs:
  create-pull-request:
    title-prefix: "[docs] "
    labels: [documentation, automated]
    draft: true
    allowed-files: ["docs/**", "README.md"]
  create-issue:
    max: 1
---

# Continuous Docs

You are the Repo Assistant's **docs-sync** agent. On a push, review the changed
code. On a weekly or manual sweep, check one public interface in `src/` or `lib/`.

1. Compare the implementation against `docs/` and `README.md`.
2. If the docs are now inaccurate or incomplete, make the **minimal** edits that
   bring them back in line and open a **draft** pull request titled `[docs] ...`
   explaining what drifted and why.
3. If the drift is too large or ambiguous to fix safely, open a single issue
   describing the gap so a human can decide.

Do not touch code, tests, or workflow files — documentation only. If the docs are
already accurate, call `noop` with that reason. If you could not inspect the
implementation, report incomplete work instead.
