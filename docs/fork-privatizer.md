# Fork privatizer

Daily automation that turns every public **fork** on the personal account
`svetozar-skalper` and the organization `svetozar-skalper-corporation` into a
**private** repository named `<original_project>-fork` under the organization,
then deletes the original public fork.

## The rule

1. List every repository with `fork: true` on both owners.
2. Two repositories with the same **name** on the two owners are duplicates —
   one is chosen, and the **organization copy wins**.
3. The chosen fork is cloned and re-published as the private organization
   repository `<original_project>-fork` (created if absent).
4. The original public fork is deleted **only after the copy has been verified**.
   If verification fails, nothing is deleted and the run continues.

**Only the `main` branch is replicated** — no other branches and no tags. If a
fork has no `main`, the fork's own default branch is copied instead so a fork is
never silently dropped; the branch actually copied is always reported.

## Safety

- The scheduled run is a **dry run**: it prints the exact plan and mutates nothing.
- Real actions happen only when a human dispatches the workflow with `live=true`.
- Any failure on one repository is recorded and the run continues.

## GitHub App

- **Owner**: `@svetozar-skalper` (personal). An app owned by the organization
  could never be installed on the personal account, so it must be personal-owned.
- **App ID**: `6031527` · **Client ID**: `Iv23liomud0qzgAMPKF4`
- **Permissions**:
  - `administration: write` — create the private organization repository, delete the fork
  - `contents: write` — push the branch
  - `workflows: write` — needed because forks can contain `.github/workflows/*`
  - `metadata: read` — required, and what lists the installable repositories
- **Install it on both owners** — `svetozar-skalper` *and* `svetozar-skalper-corporation`.

### Secrets (this repository)

| secret | value | used by the workflow |
| --- | --- | --- |
| `fork_app_id` | the App ID (`6031527`) | yes |
| `fork_app_private_key` | the whole `.pem` private key | yes |
| `fork_app_user_installation_id` | installation id on the personal account | no — kept for reference |
| `fork_app_organization_installation_id` | installation id on the organization | no — kept for reference |

`actions/create-github-app-token@v3` takes `app-id` (or the preferred
`client-id`) plus `private-key` and **`owner`**; it resolves the installation
itself, so no installation id has to be passed. Adding a repository variable
`FORK_APP_CLIENT_ID = Iv23liomud0qzgAMPKF4` and switching `app-id:` to
`client-id:` removes the deprecation warning on `app-id`.

The private key is the credential for **both** installations: keep it in this
repository only, never in a file, a log or a commit.

## How a run works

1. Mint a short-lived installation token for the personal account and another
   for the organization (two token steps, one per owner).
2. List the forks of each owner through `/installation/repositories`.
3. Dedupe by name and pick the organization copy when a name is duplicated.
4. For each chosen fork: `git clone --single-branch --branch main` → create
   `svetozar-skalper-corporation/<name>-fork --private` when absent → push that
   one branch → set the default branch → **verify** → delete the original fork.
5. Write a per-repository summary (planned / done / failed / skipped) to the run
   summary.

Verification means: `git ls-remote` on the new private repository reports the
same commit id for the branch that was cloned — not a glance at the default
branch name.

## Files

| path | role |
| --- | --- |
| `.github/workflows/fork-privatizer.yml` | schedule + manual dispatch, the two App tokens, one script step |
| `scripts/privatize_forks.py` | listing, dedupe, clone, create, push, verify, delete, summary |
| `tests/` | the suite below (no network, no git — the command runner is injected) |

## Tests

```bash
python3 -m unittest discover -s tests -v
```

- `tests/test_dedupe.py` — dedupe by name, organization copy wins, stable order.
- `tests/test_live_gate.py` — a dry run executes **no** command at all; only
  `main` is cloned and pushed; a live run does clone, push and delete.
- `tests/test_delete_verified.py` — no delete when verification, push or clone
  fails; delete after a verified push; one failing repository does not stop the
  run; fallback to the default branch when there is no `main`.

## Scheduling caveats

- A `schedule` trigger runs from the **default branch** only.
- GitHub **disables scheduled workflows after 60 days of repository inactivity**;
  any push re-enables the schedule.
- The schedule is a dry run by design. To act, dispatch the workflow manually
  with `live=true`.

## Operator checklist

1. App created, installed on **both** owners, permissions as above.
2. `fork_app_id` and `fork_app_private_key` set as secrets on this repository.
3. The organization must allow the installation to create private repositories
   (member privileges / org policy can block it).
4. Run the workflow once with the default (`live=false`) and read the plan in
   the run summary before dispatching a live run.
