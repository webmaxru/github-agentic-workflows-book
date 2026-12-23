---
on:
  workflow_dispatch:
model: router
model-routing:
  allowed-models: [claude-haiku-4.5, claude-sonnet-4.6]
  learning: observe
models:
  allowed: ["claude-*"]
  blocked: ["claude-opus-*"]
safe-outputs:
  noop:
---

Call `noop` to report that there is no task. This compile-only probe separates
the router's shortlist from model access policy. Neither is a price cap.
