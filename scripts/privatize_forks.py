#!/usr/bin/env python3
"""Fork privatizer.

Rule: every forked repository found on the two owners — the personal account
``svetozar-skalper`` and the organization ``svetozar-skalper-corporation`` —
becomes a PRIVATE repository named ``<original_project>-fork`` under the
organization. When the same repository name is forked on both owners the two
are duplicates and the organization copy wins; the losing copy is reported as
superseded and left untouched. The original public fork is deleted only after
the private copy has been verified.

Only the ``main`` branch is replicated (no other branches, no tags). If a fork
has no ``main`` the fork's own default branch is used instead, so a fork is
never silently dropped; the branch actually copied is always reported.

Safety: with ``live=False`` (the default, and always for the scheduled run)
nothing is mutated anywhere. The dry run still READS (it lists the forks) but
it never clones, creates, pushes or deletes.

Every shell command goes through an injectable runner, so the whole pipeline is
testable without touching git or GitHub (see tests/).
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import shutil
import subprocess
import sys
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

USER_OWNER = "svetozar-skalper"
ORG_OWNER = "svetozar-skalper-corporation"
TARGET_SUFFIX = "-fork"
REPLICATED_BRANCH = "main"
DEFAULT_TIMEOUT = 600

# Forks whose repository NAME appears here are left untouched — never cloned,
# created, pushed or deleted — while every other fork is privatized as usual.
# Override with the IGNORE_FORKS environment variable: a comma- or
# whitespace-separated list of repository names.
IGNORE_FORKS: List[str] = ["api-docs", "awesome-ai-agents", "opencode"]

Runner = Callable[..., "subprocess.CompletedProcess"]
Log = Callable[[str], None]
Outcome = Tuple[bool, str]  # (ok, reason when not ok)


# --------------------------------------------------------------------------- runner


def _run(cmd: Sequence[str], env: Optional[Dict[str, str]] = None, cwd: Optional[str] = None,
         timeout: int = DEFAULT_TIMEOUT) -> "subprocess.CompletedProcess":
    """Default runner: execute the command for real, with a timeout so a hung
    git or gh call cannot stall the run forever."""
    full_env = dict(os.environ)
    if env:
        full_env.update(env)
    try:
        return subprocess.run(list(cmd), env=full_env, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired as exc:
        out = exc.stdout if isinstance(exc.stdout, str) else ""
        return subprocess.CompletedProcess(list(cmd), 124, out, "timed out after %ss" % timeout)


def _ok(result: Any) -> bool:
    return getattr(result, "returncode", 1) == 0


def _detail(result: Any, limit: int = 240) -> str:
    """A short, loggable reason for a failed command."""
    text = (getattr(result, "stderr", "") or "").strip() or (getattr(result, "stdout", "") or "").strip()
    text = " ".join(text.split())
    return text[-limit:] if text else "no output"


def _auth_env(token: str) -> Dict[str, str]:
    """Environment that authenticates git and gh without putting the token in
    argv or on disk: git reads its config from the environment."""
    basic = base64.b64encode(("x-access-token:" + token).encode()).decode()
    return {
        "GH_TOKEN": token,
        "GIT_CONFIG_COUNT": "1",
        "GIT_CONFIG_KEY_0": "http.https://github.com/.extraheader",
        "GIT_CONFIG_VALUE_0": "AUTHORIZATION: basic " + basic,
    }


def mask_token(token: str, log: Log = print) -> None:
    """Ask Actions to redact the derived credential from the log."""
    basic = base64.b64encode(("x-access-token:" + token).encode()).decode()
    log("::add-mask::" + basic)


# --------------------------------------------------------------------------- selection


def ignored_names() -> set:
    """Repository names to leave untouched.

    The ``IGNORE_FORKS`` environment variable wins when set (comma- or
    whitespace-separated); otherwise the ``IGNORE_FORKS`` default is used.
    """
    raw = os.environ.get("IGNORE_FORKS", "")
    if raw.strip():
        return {part for part in raw.replace(",", " ").split() if part}
    return set(IGNORE_FORKS)


def select_forks(user_repos: List[Dict[str, Any]], org_repos: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Dedupe by repository name across the two owners.

    Entries sharing a name are duplicates; the organization copy wins. The
    return order is stable (first appearance wins the position).
    """
    chosen: Dict[str, Dict[str, Any]] = {}
    order: List[str] = []
    for repo in list(user_repos) + list(org_repos):
        name = repo["name"]
        if name not in chosen:
            chosen[name] = repo
            order.append(name)
        elif repo.get("owner") == ORG_OWNER and chosen[name].get("owner") != ORG_OWNER:
            chosen[name] = repo
    return [chosen[name] for name in order]


def superseded_duplicates(user_repos: List[Dict[str, Any]], org_repos: List[Dict[str, Any]],
                          selected: List[Dict[str, Any]]) -> List[Dict[str, str]]:
    """The losing copies of duplicated names: left untouched, but never silent."""
    chosen = {repo["name"]: repo["full_name"] for repo in selected}
    losers: List[Dict[str, str]] = []
    for repo in list(user_repos) + list(org_repos):
        kept = chosen.get(repo["name"])
        if kept and kept != repo["full_name"]:
            losers.append({"source": repo["full_name"],
                           "detail": "duplicate of %s — left untouched" % kept})
    return losers


def list_forks(owner: str, token: str, runner: Runner = _run) -> List[Dict[str, Any]]:
    """Every fork the App installation of ``owner`` can see."""
    jq = (
        '.repositories[] | select(.fork == true) | select(.owner.login == "%s") | '
        '{name: .name, full_name: .full_name, owner: .owner.login, '
        'default_branch: .default_branch, parent: (.parent.full_name // null)}'
    ) % owner
    result = runner(["gh", "api", "--paginate", "/installation/repositories", "--jq", jq], env=_auth_env(token))
    if not _ok(result):
        raise RuntimeError("could not list repositories for %s: %s" % (owner, _detail(result)))
    forks: List[Dict[str, Any]] = []
    for line in (result.stdout or "").splitlines():
        line = line.strip()
        if line:
            forks.append(json.loads(line))
    return forks


# --------------------------------------------------------------------------- operations


def clone_fork(repo_full_name: str, target_dir: str, branch: str, token: str, runner: Runner = _run) -> Outcome:
    """Clone ONE branch of the fork (single-branch, so nothing else comes along)."""
    result = runner(["git", "clone", "--quiet", "--single-branch", "--branch", branch,
                     "https://github.com/%s.git" % repo_full_name, target_dir], env=_auth_env(token))
    return (_ok(result), "" if _ok(result) else _detail(result))


def strip_workflows(local_dir: str, branch: str, token: str, runner: Runner = _run) -> Outcome:
    """Drop upstream CI before the push: a private repo must not arm workflows."""
    if not os.path.isdir(os.path.join(local_dir, ".github", "workflows")):
        return True, "none"
    removed = runner(["git", "-C", local_dir, "rm", "-r", "-q", "--ignore-unmatch", ".github/workflows"],
                     env=_auth_env(token), cwd=local_dir)
    if not _ok(removed):
        return False, _detail(removed)
    committed = runner(["git", "-C", local_dir, "-c", "user.name=fork-privatizer",
                        "-c", "user.email=fork-privatizer@users.noreply.github.com",
                        "commit", "-q", "-m", "chore: drop upstream CI workflows (private fork)"],
                       env=_auth_env(token), cwd=local_dir)
    if _ok(committed):
        return True, ""
    text = ((committed.stdout or "") + " " + (committed.stderr or "")).lower()
    if "nothing to commit" in text or "nothing added to commit" in text or "no changes added" in text:
        return True, "unchanged"
    return False, _detail(committed)


def local_branch_exists(local_dir: str, branch: str, token: str, runner: Runner = _run) -> bool:
    """A tag named like the branch would clone into a detached HEAD, so confirm
    a real local branch exists before pushing anything."""
    result = runner(["git", "rev-parse", "--verify", "refs/heads/%s" % branch], env=_auth_env(token), cwd=local_dir)
    return _ok(result)


def create_org_repo(org: str, target_name: str, private: bool, token: str, runner: Runner = _run) -> Outcome:
    """Create the private organization repository, or accept an existing private one.

    An existing repository is only accepted when it really is private: pushing a
    fork's content into an unrelated public repository and then deleting the fork
    would be unrecoverable.
    """
    full = "%s/%s" % (org, target_name)
    view = runner(["gh", "repo", "view", full, "--json", "name,isPrivate"], env=_auth_env(token))
    if _ok(view):
        try:
            data = json.loads(view.stdout or "{}")
        except ValueError:
            data = {}
        if data.get("isPrivate") is True:
            return True, ""
        return False, "the target %s already exists and is not private — refusing to touch it" % full
    created = runner(["gh", "repo", "create", full, "--private" if private else "--public"], env=_auth_env(token))
    return (_ok(created), "" if _ok(created) else _detail(created))


def push_branch(local_dir: str, target_url: str, branch: str, token: str, runner: Runner = _run) -> Outcome:
    """Push that one branch to the target (tags and other branches are not pushed)."""
    result = runner(["git", "push", target_url, "refs/heads/%s:refs/heads/%s" % (branch, branch)],
                    env=_auth_env(token), cwd=local_dir)
    return (_ok(result), "" if _ok(result) else _detail(result))


def set_default_branch(org: str, target_name: str, branch: str, token: str, runner: Runner = _run) -> Outcome:
    result = runner(["gh", "api", "-X", "PATCH", "/repos/%s/%s" % (org, target_name), "-f", "default_branch=%s" % branch],
                    env=_auth_env(token))
    return (_ok(result), "" if _ok(result) else _detail(result))


def disable_actions(org: str, target_name: str, token: str, runner: Runner = _run) -> Outcome:
    result = runner(["gh", "api", "-X", "PUT", "/repos/%s/%s/actions/permissions" % (org, target_name),
                     "-F", "enabled=false"], env=_auth_env(token))
    return (_ok(result), "" if _ok(result) else _detail(result))


def _local_sha(local_dir: str, branch: str, token: str, runner: Runner) -> str:
    result = runner(["git", "rev-parse", "refs/heads/%s" % branch], env=_auth_env(token), cwd=local_dir)
    return (result.stdout or "").strip() if _ok(result) else ""


def _remote_sha(repo_full_name: str, branch: str, token: str, runner: Runner) -> str:
    result = runner(["git", "ls-remote", "https://github.com/%s.git" % repo_full_name, "refs/heads/%s" % branch],
                    env=_auth_env(token))
    if not _ok(result):
        return ""
    for line in (result.stdout or "").splitlines():
        sha, _, ref = line.partition("\t")
        if ref == "refs/heads/%s" % branch:
            return sha
    return ""


def verify_push(local_dir: str, target_url: str, branch: str, token: str, runner: Runner = _run) -> bool:
    """Real verification: the branch must exist on the target at the same commit.

    A wrong or missing commit id on the target fails; so a fresh empty target
    cannot pass by accident.
    """
    local_sha = _local_sha(local_dir, branch, token, runner)
    if not local_sha:
        return False
    result = runner(["git", "ls-remote", target_url, "refs/heads/%s" % branch], env=_auth_env(token))
    if not _ok(result):
        return False
    for line in (result.stdout or "").splitlines():
        sha, _, ref = line.partition("\t")
        if ref == "refs/heads/%s" % branch:
            return sha == local_sha
    return False


def source_unchanged(repo_full_name: str, local_dir: str, branch: str, token: str, runner: Runner = _run) -> bool:
    """The fork must not have advanced since the clone, or deleting it would
    throw the newer commits away."""
    local_sha = _local_sha(local_dir, branch, token, runner)
    if not local_sha:
        return False
    return _remote_sha(repo_full_name, branch, token, runner) == local_sha


def delete_original_fork(repo_full_name: str, token: str, runner: Runner = _run) -> Outcome:
    result = runner(["gh", "repo", "delete", repo_full_name, "--yes"], env=_auth_env(token))
    return (_ok(result), "" if _ok(result) else _detail(result))


# --------------------------------------------------------------------------- pipeline


def privatize_one(fork: Dict[str, Any], tokens: Dict[str, str], workdir: str, org_owner: str = ORG_OWNER,
                  runner: Runner = _run, log: Log = print) -> Dict[str, Any]:
    """Clone main -> strip workflows -> create private org repo (Actions off) -> push main -> set default branch
    -> verify -> confirm the fork has not moved -> delete it. Never raises."""
    name = fork["name"]
    source = fork["full_name"]
    target_name = name + TARGET_SUFFIX
    target_full = "%s/%s" % (org_owner, target_name)
    target_url = "https://github.com/%s.git" % target_full
    fallback = fork.get("default_branch") or REPLICATED_BRANCH
    source_token = tokens["user"] if fork.get("owner") == USER_OWNER else tokens["org"]
    local_dir = os.path.join(workdir, name)
    actions: List[str] = []

    def outcome(status: str, detail: str) -> Dict[str, Any]:
        log("      %s: %s (%s)" % (status, detail, ", ".join(actions) or "-"))
        return {"source": source, "target": target_full, "status": status, "actions": list(actions), "detail": detail}

    try:
        branch = REPLICATED_BRANCH
        ok, reason = clone_fork(source, local_dir, branch, source_token, runner)
        if not (ok and local_branch_exists(local_dir, branch, source_token, runner)):
            if fallback == branch:
                actions.append("clone:failed")
                return outcome("failed", "could not clone branch %s (%s)" % (branch, reason))
            shutil.rmtree(local_dir, ignore_errors=True)
            branch = fallback
            ok, reason = clone_fork(source, local_dir, branch, source_token, runner)
            if not (ok and local_branch_exists(local_dir, branch, source_token, runner)):
                actions.append("clone:failed")
                return outcome("failed", "could not clone branch %s or %s (%s)"
                               % (REPLICATED_BRANCH, fallback, reason))
        actions.append("clone:ok(%s)" % branch)

        ok, reason = strip_workflows(local_dir, branch, source_token, runner)
        if not ok:
            actions.append("strip:failed")
            return outcome("failed", "could not strip upstream workflows (%s)" % reason)
        actions.append("strip:ok(%s)" % (reason or "removed"))

        ok, reason = create_org_repo(org_owner, target_name, True, tokens["org"], runner)
        if not ok:
            actions.append("create_target:failed")
            return outcome("failed", "could not create the private organization repository (%s)" % reason)
        actions.append("create_target:ok")

        ok, reason = disable_actions(org_owner, target_name, tokens["org"], runner)
        actions.append("actions_off:ok" if ok else "actions_off:failed(%s)" % reason)

        ok, reason = push_branch(local_dir, target_url, branch, tokens["org"], runner)
        if not ok:
            actions.append("push:failed")
            return outcome("failed", "could not push branch %s (%s)" % (branch, reason))
        actions.append("push:ok(%s)" % branch)

        ok, reason = set_default_branch(org_owner, target_name, branch, tokens["org"], runner)
        actions.append("default_branch:ok" if ok else "default_branch:failed(%s)" % reason)

        if not verify_push(local_dir, target_url, branch, tokens["org"], runner):
            actions.append("verify:failed")
            return outcome("failed", "verification of branch %s failed — the original fork was NOT deleted" % branch)
        actions.append("verify:ok(%s)" % branch)

        if not source_unchanged(source, local_dir, branch, source_token, runner):
            actions.append("source_moved")
            return outcome("failed", "the fork moved after the clone — NOT deleted; run again to copy the newer commits")

        ok, reason = delete_original_fork(source, source_token, runner)
        if not ok:
            actions.append("delete:failed")
            return outcome("failed", "verification passed but the original fork could not be deleted (%s)" % reason)
        actions.append("delete:ok")

        return outcome("done", "private copy created from branch %s; original fork deleted" % branch)
    except Exception as exc:  # one bad repository must never abort the run
        actions.append("error")
        return outcome("failed", "unexpected error: %s" % exc)
    finally:
        shutil.rmtree(local_dir, ignore_errors=True)


def run_all(live: bool, tokens: Optional[Dict[str, str]], user_repos: List[Dict[str, Any]],
            org_repos: List[Dict[str, Any]], workdir: str, org_owner: str = ORG_OWNER,
            runner: Runner = _run, log: Log = print,
            notes: Optional[List[str]] = None) -> Dict[str, List[Dict[str, Any]]]:
    summary: Dict[str, List[Dict[str, Any]]] = {"planned": [], "done": [], "failed": [], "skipped": [],
                                                "superseded": [], "notes": list(notes or [])}
    selected = select_forks(user_repos, org_repos)
    summary["superseded"] = superseded_duplicates(user_repos, org_repos, selected)

    ignore = ignored_names()
    for fork in selected:
        name = fork["name"]
        source = fork["full_name"]
        if name in ignore:
            summary["skipped"].append({"source": source, "detail": "ignored (listed in IGNORE_FORKS)"})
            continue
        if name.endswith(TARGET_SUFFIX):
            summary["skipped"].append({"source": source, "detail": "name already ends with %s" % TARGET_SUFFIX})
            continue
        target_full = "%s/%s%s" % (org_owner, name, TARGET_SUFFIX)
        if not live:
            duplicated = any(r["name"] == name for r in user_repos) and any(r["name"] == name for r in org_repos)
            note = " (duplicate across owners — the organization copy wins)" if duplicated else ""
            log("PLAN %s -> %s%s" % (source, target_full, note))
            log("      clone branch %s of https://github.com/%s.git" % (REPLICATED_BRANCH, source))
            log("      remove .github/workflows from the clone (no CI in the private copy)")
            log("      create private %s when absent" % target_full)
            log("      disable Actions on %s" % target_full)
            log("      push branch %s only (no other branches, no tags)" % REPLICATED_BRANCH)
            log("      set the default branch to %s" % REPLICATED_BRANCH)
            log("      verify the pushed branch")
            log("      delete the original fork %s" % source)
            summary["planned"].append({"source": source, "target": target_full})
            continue
        log("::group::%s" % source)
        result = privatize_one(fork, tokens or {}, workdir, org_owner=org_owner, runner=runner, log=log)
        log("::endgroup::")
        if result["status"] == "done":
            summary["done"].append(result)
        else:
            summary["failed"].append(result)

    return summary


# --------------------------------------------------------------------------- reporting


def _cell(text: Any) -> str:
    return " ".join(str(text).replace("|", "\\|").split())


def render_summary(summary: Dict[str, List[Dict[str, Any]]], live: bool) -> str:
    lines = ["# Fork privatizer — %s" % ("live run" if live else "dry run"), ""]
    lines.append("| result | source | target | detail |")
    lines.append("| --- | --- | --- | --- |")
    for item in summary["planned"]:
        lines.append("| planned | `%s` | `%s` | would clone %s, create, push, verify, delete |"
                     % (_cell(item["source"]), _cell(item["target"]), REPLICATED_BRANCH))
    for item in summary["done"]:
        lines.append("| done | `%s` | `%s` | %s |" % (_cell(item["source"]), _cell(item["target"]), _cell(item["detail"])))
    for item in summary["failed"]:
        lines.append("| failed | `%s` | `%s` | %s |"
                     % (_cell(item["source"]), _cell(item.get("target", "-")), _cell(item["detail"])))
    for item in summary["skipped"]:
        lines.append("| skipped | `%s` | - | %s |" % (_cell(item["source"]), _cell(item["detail"])))
    for item in summary.get("superseded", []):
        lines.append("| superseded | `%s` | - | %s |" % (_cell(item["source"]), _cell(item["detail"])))
    for note in summary.get("notes", []):
        lines.append("| note | - | - | %s |" % _cell(note))
    if not any(summary.get(key) for key in ("planned", "done", "failed", "skipped", "superseded")):
        lines.append("| - | - | - | no forked repositories found |")
    also = " (nothing was mutated)" if not live else ""
    lines += ["", "planned=%d done=%d failed=%d skipped=%d superseded=%d%s" % (
        len(summary["planned"]), len(summary["done"]), len(summary["failed"]), len(summary["skipped"]),
        len(summary.get("superseded", [])), also)]
    return "\n".join(lines) + "\n"


def write_summary(path: Optional[str], text: str) -> None:
    if path:
        with open(path, "a") as handle:
            handle.write(text)


def run_exit_code(live: bool, summary: Dict[str, List[Dict[str, Any]]]) -> int:
    """Non-zero when something needs attention: a listing problem, or a live run
    in which a repository failed."""
    if summary.get("notes"):
        return 1
    if live and summary.get("failed"):
        return 1
    return 0


# --------------------------------------------------------------------------- cli


def repos_from_file(path: str) -> List[Dict[str, Any]]:
    repos: List[Dict[str, Any]] = []
    with open(path) as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            owner, _, name = line.partition("/")
            if owner and name:
                repos.append({"name": name, "full_name": "%s/%s" % (owner, name), "owner": owner,
                              "default_branch": REPLICATED_BRANCH, "parent": None})
    return repos


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Privatize forked repositories into the organization")
    parser.add_argument("--live", action="store_true", help="perform real actions (default: dry-run)")
    parser.add_argument("--user-repos-file", help="offline list of 'owner/name' lines for the personal account")
    parser.add_argument("--org-repos-file", help="offline list of 'owner/name' lines for the organization")
    parser.add_argument("--user-owner", default=USER_OWNER)
    parser.add_argument("--org-owner", default=ORG_OWNER)
    parser.add_argument("--workdir", default=os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "fork-privatizer"))
    parser.add_argument("--summary-file", default=os.environ.get("GITHUB_STEP_SUMMARY"))
    args = parser.parse_args(argv)

    user_token = os.environ.get("FORK_USER_TOKEN", "")
    org_token = os.environ.get("FORK_ORG_TOKEN", "")
    tokens = {"user": user_token, "org": org_token}
    notes: List[str] = []

    os.makedirs(args.workdir, exist_ok=True)

    if args.user_repos_file and args.org_repos_file:
        user_repos = repos_from_file(args.user_repos_file)
        org_repos = repos_from_file(args.org_repos_file)
    else:
        if not (user_token and org_token):
            print("error: FORK_USER_TOKEN and FORK_ORG_TOKEN are required to list repositories", file=sys.stderr)
            return 2
        mask_token(user_token)
        mask_token(org_token)
        user_repos = []
        org_repos = []
        # one owner's listing failure must not block the other owner
        for owner, token, label in ((args.user_owner, user_token, "user"), (args.org_owner, org_token, "org")):
            try:
                found = list_forks(owner, token)
            except Exception as exc:
                notes.append("could not list %s (%s): %s" % (label, owner, exc))
                print("warning: could not list %s (%s): %s" % (label, owner, exc), file=sys.stderr)
                continue
            if label == "user":
                user_repos = found
            else:
                org_repos = found

    if args.live and not (user_token and org_token):
        print("error: --live requires FORK_USER_TOKEN and FORK_ORG_TOKEN", file=sys.stderr)
        return 2

    summary = run_all(args.live, tokens, user_repos, org_repos, args.workdir, org_owner=args.org_owner, notes=notes)
    text = render_summary(summary, args.live)
    print(text)
    write_summary(args.summary_file, text)
    return run_exit_code(args.live, summary)


if __name__ == "__main__":
    raise SystemExit(main())
