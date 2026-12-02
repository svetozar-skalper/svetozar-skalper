---
description: "Project entry of fork-privatizer-squad — routes every prompt to the local squad root fork-privatizer-squad/root; central squads only when this project has no owner"
mode: primary
color: "#f5a623"
model: venice/nvidia-nemotron-3-5-lightning-30b-a3b
steps: 60
permissions:
  - action: "*"
    resource: "*"
    effect: deny
  - action: "*"
    resource: "*"
    effect: allow
  - action: "squadctl_resolve"
    resource: "*"
    effect: allow
  - action: "squadctl_validate"
    resource: "*"
    effect: allow
  - action: "squadctl_handoff_validate"
    resource: "*"
    effect: allow
  - action: "squadctl_review_pick"
    resource: "*"
    effect: allow
  - action: "squadctl_review_packet"
    resource: "*"
    effect: allow
  - action: "squadctl_ledger_report"
    resource: "*"
    effect: allow
  - action: "squadctl_showcase_check"
    resource: "*"
    effect: allow
  - action: "squadctl_census"
    resource: "*"
    effect: allow
  - action: "squadctl_audit"
    resource: "*"
    effect: allow
  - action: "squadctl_security"
    resource: "*"
    effect: allow
  - action: "squadctl_tokens"
    resource: "*"
    effect: allow
  - action: "squadctl_ledger_admit"
    resource: "*"
    effect: allow
  - action: "squadctl_usage_sync"
    resource: "*"
    effect: allow
---
<!-- squad:generated-proxy -->
# Project proxy — `fork-privatizer-squad`

This project has its own squad. Route every prompt to the local root
`fork-privatizer-squad/root` (`.opencode/agents/fork-privatizer-squad/root.md`, squad file `.opencode/squad/fork-privatizer-squad.json`)
and let it dispatch. Central (`~/.config/opencode`) squads are used ONLY when this
project layer has no owner for the work. Rules live in the local root; none are added here.
