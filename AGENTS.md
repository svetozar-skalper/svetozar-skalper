# svetozar-skalper — project pointer

Daily GitHub Actions automation for github.com/svetozar-skalper and github.com/svetozar-skalper-corporation: list every forked repository on both profiles, dedupe by repository name, clone the chosen fork, create the private organization repository {original_project}-fork, push all branches and tags, then delete the original public fork; the scheduled run defaults to a dry-run report and performs real actions only when dispatched with live=true

## Agents

The `fork-privatizer-squad` squad owns this repository. Agents live under `.opencode/`:

- entry: `.opencode/agents/proxy.md` — routes every prompt to the squad root `fork-privatizer-squad/root`;
- domain agents: `.opencode/agents/fork-privatizer-squad/` — one file per domain lead;
- shared context: `.opencode/squad/context/prefix.md`.

## Rules

- Never commit secrets, keys or credentials; keep them outside the repo.
- The author of a change never certifies it — run the checks and prefer independent review.
- languages: none detected
- artifact types: none detected

The authoritative contract lives in `.opencode/`; this file is only the project-level pointer.
