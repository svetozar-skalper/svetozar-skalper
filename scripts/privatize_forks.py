#!/usr/bin/env python3
"""Fork privatizer.

Rule: every forked repository found on the two owners — the personal account
``svetozar-skalper`` and the organization ``svetozar-skalper-corporation`` —
becomes a PRIVATE repository named ``<original_project>-fork`` under the
organization. When the same repository name is forked on both owners the two
are duplicates and the organization copy wins. The original public fork is
deleted only after the private copy has been verified.

Only the ``main`` branch is replicated (no other branches, no tags). If a fork
has no ``main`` the fork's own default branch is used instead, so a fork is
never silently dropped; the branch actually copied is always reported.

Safety: with ``live=False`` (the default, and always for the scheduled run)
nothing is mutated anywhere — the exact per-repo plan is printed instead.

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
from typing import Any, Callable, Dict, List, Optional, Sequence

USER_OWNER = "svetozar-skalper"
ORG_OWNER = "svetozar-skalper-corporation"
TARGET_SUFFIX = "-fork"
REPLICATED_BRANCH = "main"

Runner = Callable[..., "subprocess.CompletedProcess"]
Log = Callable[[str], None]


# --------------------------------------------------------------------------- runner


def _run(cmd: Sequence[str], env: Optional[Dict[str, str]] = None, cwd: Optional[str] = None) -> "subprocess.CompletedProcess":
    """Default runner: execute the command for real."""
    full_env = dict(os.environ)
    if env:
        full_env.update(env)
    return subprocess.run(list(cmd), env=full_env, cwd=cwd, capture_output=True, text=True)


def _ok(result: Any) -> bool:
    return getattr(result, "returncode", 1) == 0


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


def list_forks(owner: str, token: str, runner: Runner = _run) -> List[Dict[str, Any]]:
    """Every fork the App installation of ``owner`` can see."""
    jq = (
        '.repositories[] | select(.fork == true) | select(.owner.login == "%s") | '
        '{name: .name, full_name: .full_name, owner: .owner.login, '
        'default_branch: .default_branch, parent: (.parent.full_name // null)}'
    ) % owner
    result = runner(["gh", "api", "--paginate", "/installation/repositories", "--jq", jq], env=_auth_env(token))
    if not _ok(result):
        raise RuntimeError("could not list repositories for %s: %s" % (owner, (result.stderr or "").strip()))
    forks: List[Dict[str, Any]] = []
    for line in (result.stdout or "").splitlines():
        line = line.strip()
        if line:
            forks.append(json.loads(line))
    return forks


# --------------------------------------------------------------------------- operations


def clone_fork(repo_full_name: str, target_dir: str, branch: str, token: str, runner: Runner = _run) -> bool:
    """Clone ONE branch of the fork (single-branch, so nothing else comes along)."""
    result = runner(["git", "clone", "--quiet", "--single-branch", "--branch", branch,
                     "https://github.com/%s.git" % repo_full_name, target_dir], env=_auth_env(token))
    return _ok(result)


def create_org_repo(org: str, target_name: str, private: bool, token: str, runner: Runner = _run) -> bool:
    """Create the private organization repository, or accept it if it exists."""
    full = "%s/%s" % (org, target_name)
    view = runner(["gh", "repo", "view", full, "--json", "name"], env=_auth_env(token))
    if _ok(view):
        return True
    created = runner(["gh", "repo", "create", full, "--private" if private else "--public"], env=_auth_env(token))
    return _ok(created)


def push_branch(local_dir: str, target_url: str, branch: str, token: str, runner: Runner = _run) -> bool:
    """Push that one branch to the target (tags and other branches are not pushed)."""
    result = runner(["git", "push", target_url, "refs/heads/%s:refs/heads/%s" % (branch, branch)],
                    env=_auth_env(token), cwd=local_dir)
    return _ok(result)


def set_default_branch(org: str, target_name: str, branch: str, token: str, runner: Runner = _run) -> bool:
    result = runner(["gh", "api", "-X", "PATCH", "/repos/%s/%s" % (org, target_name), "-f", "default_branch=%s" % branch],
                    env=_auth_env(token))
    return _ok(result)


def verify_push(local_dir: str, target_url: str, branch: str, token: str, runner: Runner = _run) -> bool:
    """Real verification: the branch must exist on the target at the same commit."""
    env = _auth_env(token)
    local = runner(["git", "rev-parse", "refs/heads/%s" % branch], env=env, cwd=local_dir)
    if not _ok(local):
        return False
    local_sha = (local.stdout or "").strip()
    if not local_sha:
        return False
    remote = runner(["git", "ls-remote", target_url, "refs/heads/%s" % branch], env=env)
    if not _ok(remote):
        return False
    for line in (remote.stdout or "").splitlines():
        sha, _, ref = line.partition("\t")
        if ref == "refs/heads/%s" % branch and sha == local_sha:
            return True
    return False


def delete_original_fork(repo_full_name: str, token: str, runner: Runner = _run) -> bool:
    result = runner(["gh", "repo", "delete", repo_full_name, "--yes"], env=_auth_env(token))
    return _ok(result)


# --------------------------------------------------------------------------- pipeline


def privatize_one(fork: Dict[str, Any], tokens: Dict[str, str], workdir: str, org_owner: str = ORG_OWNER,
                  runner: Runner = _run, log: Log = print) -> Dict[str, Any]:
    """Clone main -> create private org repo -> push main -> set default branch
    -> verify -> delete the original fork (only after verification). Never raises."""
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
        return {"source": source, "target": target_full, "status": status, "actions": actions, "detail": detail}

    try:
        branch = REPLICATED_BRANCH
        if not clone_fork(source, local_dir, branch, source_token, runner):
            if fallback == branch:
                actions.append("clone:failed")
                return outcome("failed", "could not clone branch %s" % branch)
            # this fork has no main: fall back to its own default branch
            shutil.rmtree(local_dir, ignore_errors=True)
            branch = fallback
            if not clone_fork(source, local_dir, branch, source_token, runner):
                actions.append("clone:failed")
                return outcome("failed", "could not clone branch %s or %s" % (REPLICATED_BRANCH, fallback))
        actions.append("clone:ok(%s)" % branch)

        if not create_org_repo(org_owner, target_name, True, tokens["org"], runner):
            actions.append("create_target:failed")
            return outcome("failed", "could not create the private organization repository")
        actions.append("create_target:ok")

        if not push_branch(local_dir, target_url, branch, tokens["org"], runner):
            actions.append("push:failed")
            return outcome("failed", "could not push branch %s" % branch)
        actions.append("push:ok(%s)" % branch)

        if set_default_branch(org_owner, target_name, branch, tokens["org"], runner):
            actions.append("default_branch:ok")
        else:
            actions.append("default_branch:failed")

        if not verify_push(local_dir, target_url, branch, tokens["org"], runner):
            actions.append("verify:failed")
            return outcome("failed", "verification of branch %s failed — the original fork was NOT deleted" % branch)
        actions.append("verify:ok(%s)" % branch)

        if not delete_original_fork(source, source_token, runner):
            actions.append("delete:failed")
            return outcome("failed", "verification passed but the original fork could not be deleted")
        actions.append("delete:ok")

        return outcome("done", "private copy created from branch %s; original fork deleted" % branch)
    except Exception as exc:  # one bad repository must never abort the run
        actions.append("error")
        return outcome("failed", "unexpected error: %s" % exc)
    finally:
        shutil.rmtree(local_dir, ignore_errors=True)


def run_all(live: bool, tokens: Optional[Dict[str, str]], user_repos: List[Dict[str, Any]],
            org_repos: List[Dict[str, Any]], workdir: str, org_owner: str = ORG_OWNER,
            runner: Runner = _run, log: Log = print) -> Dict[str, List[Dict[str, Any]]]:
    summary: Dict[str, List[Dict[str, Any]]] = {"planned": [], "done": [], "failed": [], "skipped": []}
    selected = select_forks(user_repos, org_repos)

    for fork in selected:
        name = fork["name"]
        source = fork["full_name"]
        if name.endswith(TARGET_SUFFIX):
            summary["skipped"].append({"source": source, "detail": "name already ends with %s" % TARGET_SUFFIX})
            continue
        target_full = "%s/%s%s" % (org_owner, name, TARGET_SUFFIX)
        if not live:
            duplicated = any(r["name"] == name for r in user_repos) and any(r["name"] == name for r in org_repos)
            note = " (duplicate across owners — the organization copy wins)" if duplicated else ""
            log("PLAN %s -> %s%s" % (source, target_full, note))
            log("      clone branch %s of https://github.com/%s.git" % (REPLICATED_BRANCH, source))
            log("      create private %s when absent" % target_full)
            log("      push branch %s only (no other branches, no tags)" % REPLICATED_BRANCH)
            log("      set the default branch to %s" % REPLICATED_BRANCH)
            log("      verify the pushed branch")
            log("      delete the original fork %s" % source)
            summary["planned"].append({"source": source, "target": target_full})
            continue
        log("::group::%s" % source)
        result = privatize_one(fork, tokens or {}, workdir, org_owner=org_owner, runner=runner, log=log)
        log("      %s: %s (%s)" % (result["status"], result["detail"], ", ".join(result["actions"])))
        log("::endgroup::")
        if result["status"] == "done":
            summary["done"].append(result)
        else:
            summary["failed"].append(result)

    return summary


# --------------------------------------------------------------------------- reporting


def render_summary(summary: Dict[str, List[Dict[str, Any]]], live: bool) -> str:
    lines = ["# Fork privatizer — %s" % ("live run" if live else "dry run"), ""]
    lines.append("| result | source | target | detail |")
    lines.append("| --- | --- | --- | --- |")
    for item in summary["planned"]:
        lines.append("| planned | `%s` | `%s` | would clone %s, create, push, verify, delete |"
                     % (item["source"], item["target"], REPLICATED_BRANCH))
    for item in summary["done"]:
        lines.append("| done | `%s` | `%s` | %s |" % (item["source"], item["target"], item["detail"]))
    for item in summary["failed"]:
        lines.append("| failed | `%s` | `%s` | %s |" % (item["source"], item.get("target", "-"), item["detail"]))
    for item in summary["skipped"]:
        lines.append("| skipped | `%s` | - | %s |" % (item["source"], item["detail"]))
    if not any(summary[key] for key in summary):
        lines.append("| - | - | - | no forked repositories found |")
    also = " (nothing was mutated)" if not live else ""
    lines += ["", "planned=%d done=%d failed=%d skipped=%d%s" % (
        len(summary["planned"]), len(summary["done"]), len(summary["failed"]), len(summary["skipped"]), also)]
    return "\n".join(lines) + "\n"


def write_summary(path: Optional[str], text: str, log: Log = print) -> None:
    if path:
        with open(path, "a") as handle:
            handle.write(text)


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
                              "default_branch": "main", "parent": None})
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

    os.makedirs(args.workdir, exist_ok=True)

    try:
        if args.user_repos_file and args.org_repos_file:
            user_repos = repos_from_file(args.user_repos_file)
            org_repos = repos_from_file(args.org_repos_file)
        else:
            if not (user_token and org_token):
                print("error: FORK_USER_TOKEN and FORK_ORG_TOKEN are required to list repositories", file=sys.stderr)
                return 2
            mask_token(user_token)
            mask_token(org_token)
            user_repos = list_forks(args.user_owner, user_token)
            org_repos = list_forks(args.org_owner, org_token)
    except Exception as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1

    if args.live and not (user_token and org_token):
        print("error: --live requires FORK_USER_TOKEN and FORK_ORG_TOKEN", file=sys.stderr)
        return 2

    summary = run_all(args.live, tokens, user_repos, org_repos, args.workdir, org_owner=args.org_owner)
    text = render_summary(summary, args.live)
    print(text)
    write_summary(args.summary_file, text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
