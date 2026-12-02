"""Shared test double: a runner that records commands instead of executing them."""

import subprocess


class FakeRunner:
    """Stands in for ``privatize_forks._run``.

    ``handler(cmd) -> (returncode, stdout, stderr)`` decides each response.
    Every invocation is recorded so a test can assert exactly what was (and
    was not) executed.
    """

    def __init__(self, handler=None):
        self.calls = []
        self.handler = handler

    def __call__(self, cmd, env=None, cwd=None):
        cmd = [str(part) for part in cmd]
        self.calls.append({"cmd": cmd, "env": dict(env or {}), "cwd": cwd})
        if self.handler is not None:
            returncode, out, err = self.handler(cmd)
        else:
            returncode, out, err = 0, "", ""
        return subprocess.CompletedProcess(cmd, returncode, out, err)

    def commands(self):
        return [" ".join(call["cmd"]) for call in self.calls]

    def mutating(self):
        """Commands that change anything anywhere."""
        markers = ("clone", "push", "create", "delete", "PATCH")
        return [command for command in self.commands() if any(marker in command for marker in markers)]

    def deletes(self):
        return [call["cmd"] for call in self.calls if call["cmd"][:3] == ["gh", "repo", "delete"]]
