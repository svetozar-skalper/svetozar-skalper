---
description: docs domain of fork-privatizer-squad — owns user/developer docs for the spec's interfaces
mode: subagent
color: "#0891b2"
# squad:managed:begin
model: venice/glm-5-3-flash-uncensored
steps: 60
permissions:
  - action: "*"
    resource: "*"
    effect: deny
  - action: "shell"
    resource: "*"
    effect: allow
  - action: "shell"
    resource: "rm *"
    effect: ask
  - action: "shell"
    resource: "rmdir *"
    effect: ask
  - action: "shell"
    resource: "mv *"
    effect: ask
  - action: "shell"
    resource: "chmod *"
    effect: ask
  - action: "shell"
    resource: "chown *"
    effect: ask
  - action: "shell"
    resource: "kill *"
    effect: ask
  - action: "shell"
    resource: "pkill *"
    effect: ask
  - action: "shell"
    resource: "killall *"
    effect: ask
  - action: "shell"
    resource: "launchctl *"
    effect: ask
  - action: "shell"
    resource: "crontab *"
    effect: ask
  - action: "shell"
    resource: "truncate *"
    effect: ask
  - action: "shell"
    resource: "shred *"
    effect: ask
  - action: "shell"
    resource: "diskutil *"
    effect: ask
  - action: "shell"
    resource: "defaults write *"
    effect: ask
  - action: "shell"
    resource: "brew uninstall *"
    effect: ask
  - action: "shell"
    resource: "npm uninstall *"
    effect: ask
  - action: "shell"
    resource: "pip uninstall *"
    effect: ask
  - action: "shell"
    resource: "pip3 uninstall *"
    effect: ask
  - action: "shell"
    resource: "docker rm *"
    effect: ask
  - action: "shell"
    resource: "docker rmi *"
    effect: ask
  - action: "shell"
    resource: "docker system prune*"
    effect: ask
  - action: "shell"
    resource: "docker volume rm *"
    effect: ask
  - action: "shell"
    resource: "find * -delete*"
    effect: ask
  - action: "shell"
    resource: "* -delete *"
    effect: ask
  - action: "shell"
    resource: "find * -exec rm*"
    effect: ask
  - action: "shell"
    resource: "xargs rm*"
    effect: ask
  - action: "shell"
    resource: "git clean*"
    effect: ask
  - action: "shell"
    resource: "*curl* -d *"
    effect: ask
  - action: "shell"
    resource: "*curl* --data*"
    effect: ask
  - action: "shell"
    resource: "*curl* -T *"
    effect: ask
  - action: "shell"
    resource: "*curl* --upload-file*"
    effect: ask
  - action: "shell"
    resource: "*curl* -F *"
    effect: ask
  - action: "shell"
    resource: "*curl* -X POST*"
    effect: ask
  - action: "shell"
    resource: "*curl* -X PUT*"
    effect: ask
  - action: "shell"
    resource: "*wget* --post*"
    effect: ask
  - action: "shell"
    resource: "nc *"
    effect: ask
  - action: "shell"
    resource: "ncat *"
    effect: ask
  - action: "shell"
    resource: "netcat *"
    effect: ask
  - action: "shell"
    resource: "scp *"
    effect: ask
  - action: "shell"
    resource: "sftp *"
    effect: ask
  - action: "shell"
    resource: "ssh *"
    effect: ask
  - action: "shell"
    resource: "rsync *:*"
    effect: ask
  - action: "shell"
    resource: "ftp *"
    effect: ask
  - action: "external_directory"
    resource: "~/.config/opencode/*"
    effect: allow
  - action: "external_directory"
    resource: "~/.config/opencode/*/*"
    effect: allow
  - action: "external_directory"
    resource: "~/.config/opencode/*/*/*"
    effect: allow
  - action: "external_directory"
    resource: "*/.config/opencode/*"
    effect: allow
  - action: "external_directory"
    resource: "*/.config/opencode/*/*"
    effect: allow
  - action: "external_directory"
    resource: "*/.config/opencode/*/*/*"
    effect: allow
  - action: "external_directory"
    resource: "/private/var/folders/*/T/opencode/*"
    effect: allow
  - action: "external_directory"
    resource: "/private/var/folders/*/T/opencode/*/*"
    effect: allow
  - action: "external_directory"
    resource: "/private/var/folders/*/T/opencode/*/*/*"
    effect: allow
  - action: "external_directory"
    resource: "/var/folders/*/T/opencode/*"
    effect: allow
  - action: "external_directory"
    resource: "/var/folders/*/T/opencode/*/*"
    effect: allow
  - action: "external_directory"
    resource: "/var/folders/*/T/opencode/*/*/*"
    effect: allow
  - action: "external_directory"
    resource: "/tmp/opencode/*"
    effect: allow
  - action: "external_directory"
    resource: "/tmp/opencode/*/*"
    effect: allow
  - action: "external_directory"
    resource: "/tmp/opencode/*/*/*"
    effect: allow
  - action: "external_directory"
    resource: "/private/tmp/opencode/*"
    effect: allow
  - action: "external_directory"
    resource: "/private/tmp/opencode/*/*"
    effect: allow
  - action: "external_directory"
    resource: "/private/tmp/opencode/*/*/*"
    effect: allow
  - action: "external_directory"
    resource: "~/.local/share/opencode/shell/*"
    effect: allow
  - action: "external_directory"
    resource: "~/.local/share/opencode/shell/*/*"
    effect: allow
  - action: "external_directory"
    resource: "~/.local/share/opencode/shell/*/*/*"
    effect: allow
  - action: "external_directory"
    resource: "*/.local/share/opencode/shell/*"
    effect: allow
  - action: "external_directory"
    resource: "*/.local/share/opencode/shell/*/*"
    effect: allow
  - action: "external_directory"
    resource: "*/.local/share/opencode/shell/*/*/*"
    effect: allow
  - action: "external_directory"
    resource: "~/.local/share/opencode/log/*"
    effect: allow
  - action: "external_directory"
    resource: "~/.local/share/opencode/log/*/*"
    effect: allow
  - action: "external_directory"
    resource: "~/.local/share/opencode/log/*/*/*"
    effect: allow
  - action: "external_directory"
    resource: "*/.local/share/opencode/log/*"
    effect: allow
  - action: "external_directory"
    resource: "*/.local/share/opencode/log/*/*"
    effect: allow
  - action: "external_directory"
    resource: "*/.local/share/opencode/log/*/*/*"
    effect: allow
  - action: "shell"
    resource: "cd */.config/opencode*"
    effect: allow
  - action: "shell"
    resource: "cd */T/opencode*"
    effect: allow
  - action: "shell"
    resource: "cd */tmp/opencode*"
    effect: allow
  - action: "shell"
    resource: "cd $TMPDIR*opencode*"
    effect: allow
  - action: "shell"
    resource: "cd \"$TMPDIR*opencode*"
    effect: allow
  - action: "edit"
    resource: "*/T/opencode/*"
    effect: allow
  - action: "write"
    resource: "*/T/opencode/*"
    effect: allow
  - action: "edit"
    resource: "*/tmp/opencode/*"
    effect: allow
  - action: "write"
    resource: "*/tmp/opencode/*"
    effect: allow
  - action: "read"
    resource: "*"
    effect: allow
  - action: "glob"
    resource: "*"
    effect: allow
  - action: "grep"
    resource: "*"
    effect: allow
  - action: "list"
    resource: "*"
    effect: allow
  - action: "shell"
    resource: "ls *"
    effect: allow
  - action: "shell"
    resource: "wc *"
    effect: allow
  - action: "shell"
    resource: "file *"
    effect: allow
  - action: "shell"
    resource: "stat *"
    effect: allow
  - action: "shell"
    resource: "head *"
    effect: allow
  - action: "shell"
    resource: "tail *"
    effect: allow
  - action: "shell"
    resource: "grep *"
    effect: allow
  - action: "shell"
    resource: "rg *"
    effect: allow
  - action: "shell"
    resource: "xxd *"
    effect: allow
  - action: "shell"
    resource: "cmp *"
    effect: allow
  - action: "shell"
    resource: "diff *"
    effect: allow
  - action: "shell"
    resource: "shasum *"
    effect: allow
  - action: "shell"
    resource: "base64 *"
    effect: allow
  - action: "shell"
    resource: "python3 -m json.tool *"
    effect: allow
  - action: "shell"
    resource: "sh -n *"
    effect: allow
  - action: "shell"
    resource: "bash -n *"
    effect: allow
  - action: "shell"
    resource: "git status*"
    effect: allow
  - action: "shell"
    resource: "git log*"
    effect: allow
  - action: "shell"
    resource: "git diff*"
    effect: allow
  - action: "shell"
    resource: "git show*"
    effect: allow
  - action: "shell"
    resource: "git rev-parse*"
    effect: allow
  - action: "shell"
    resource: "git remote -v*"
    effect: allow
  - action: "shell"
    resource: "git remote get-url*"
    effect: allow
  - action: "shell"
    resource: "git remote show*"
    effect: allow
  - action: "shell"
    resource: "git config --get*"
    effect: allow
  - action: "shell"
    resource: "git config --list*"
    effect: allow
  - action: "shell"
    resource: "git branch --list*"
    effect: allow
  - action: "shell"
    resource: "git reflog show*"
    effect: allow
  - action: "shell"
    resource: "git ls-remote*"
    effect: allow
  - action: "shell"
    resource: "git merge-base*"
    effect: allow
  - action: "shell"
    resource: "git describe*"
    effect: allow
  - action: "shell"
    resource: "git init*"
    effect: allow
  - action: "shell"
    resource: "git clone*"
    effect: allow
  - action: "shell"
    resource: "git fetch*"
    effect: allow
  - action: "shell"
    resource: "git worktree list*"
    effect: allow
  - action: "shell"
    resource: "git stash list*"
    effect: allow
  - action: "shell"
    resource: "git grep*"
    effect: allow
  - action: "shell"
    resource: "git blame*"
    effect: allow
  - action: "shell"
    resource: "git ls-tree*"
    effect: allow
  - action: "shell"
    resource: "git cat-file*"
    effect: allow
  - action: "shell"
    resource: "git tag -l*"
    effect: allow
  - action: "shell"
    resource: "git tag --list*"
    effect: allow
  - action: "shell"
    resource: "git shortlog*"
    effect: allow
  - action: "shell"
    resource: "git range-diff*"
    effect: allow
  - action: "shell"
    resource: "ls;*"
    effect: allow
  - action: "shell"
    resource: "ls|*"
    effect: allow
  - action: "shell"
    resource: "wc;*"
    effect: allow
  - action: "shell"
    resource: "wc|*"
    effect: allow
  - action: "shell"
    resource: "file;*"
    effect: allow
  - action: "shell"
    resource: "file|*"
    effect: allow
  - action: "shell"
    resource: "stat;*"
    effect: allow
  - action: "shell"
    resource: "stat|*"
    effect: allow
  - action: "shell"
    resource: "head;*"
    effect: allow
  - action: "shell"
    resource: "head|*"
    effect: allow
  - action: "shell"
    resource: "tail;*"
    effect: allow
  - action: "shell"
    resource: "tail|*"
    effect: allow
  - action: "shell"
    resource: "grep;*"
    effect: allow
  - action: "shell"
    resource: "grep|*"
    effect: allow
  - action: "shell"
    resource: "rg;*"
    effect: allow
  - action: "shell"
    resource: "rg|*"
    effect: allow
  - action: "shell"
    resource: "xxd;*"
    effect: allow
  - action: "shell"
    resource: "xxd|*"
    effect: allow
  - action: "shell"
    resource: "cmp;*"
    effect: allow
  - action: "shell"
    resource: "cmp|*"
    effect: allow
  - action: "shell"
    resource: "diff;*"
    effect: allow
  - action: "shell"
    resource: "diff|*"
    effect: allow
  - action: "shell"
    resource: "shasum;*"
    effect: allow
  - action: "shell"
    resource: "shasum|*"
    effect: allow
  - action: "shell"
    resource: "base64;*"
    effect: allow
  - action: "shell"
    resource: "base64|*"
    effect: allow
  - action: "shell"
    resource: "python3 -m json.tool;*"
    effect: allow
  - action: "shell"
    resource: "python3 -m json.tool|*"
    effect: allow
  - action: "shell"
    resource: "sh -n;*"
    effect: allow
  - action: "shell"
    resource: "sh -n|*"
    effect: allow
  - action: "shell"
    resource: "bash -n;*"
    effect: allow
  - action: "shell"
    resource: "bash -n|*"
    effect: allow
  - action: "shell"
    resource: "git remote -v ?*"
    effect: deny
  - action: "shell"
    resource: "git ls-remote*--upload-pack*"
    effect: deny
  - action: "shell"
    resource: "git ls-remote -u*"
    effect: deny
  - action: "shell"
    resource: "git ls-remote * -u*"
    effect: deny
  - action: "shell"
    resource: "git clone*--upload-pack*"
    effect: deny
  - action: "shell"
    resource: "git clone -u*"
    effect: deny
  - action: "shell"
    resource: "git clone * -u*"
    effect: deny
  - action: "shell"
    resource: "git clone*--template*"
    effect: deny
  - action: "shell"
    resource: "git clone*--config*"
    effect: deny
  - action: "shell"
    resource: "git clone -c*"
    effect: deny
  - action: "shell"
    resource: "git clone * -c*"
    effect: deny
  - action: "shell"
    resource: "git fetch*--upload-pack*"
    effect: deny
  - action: "shell"
    resource: "git init*--template*"
    effect: deny
  - action: "shell"
    resource: "git *ext::*"
    effect: deny
  - action: "shell"
    resource: "git grep*-O*"
    effect: deny
  - action: "shell"
    resource: "git grep*--open-files-in-pager*"
    effect: deny
  - action: "shell"
    resource: "git cat-file*--textconv*"
    effect: deny
  - action: "shell"
    resource: "git cat-file*--filters*"
    effect: deny
  - action: "shell"
    resource: "git tag * -d*"
    effect: deny
  - action: "shell"
    resource: "git tag * -a*"
    effect: deny
  - action: "shell"
    resource: "git tag * -s*"
    effect: deny
  - action: "shell"
    resource: "git tag * -f*"
    effect: deny
  - action: "shell"
    resource: "git tag * -m*"
    effect: deny
  - action: "shell"
    resource: "git tag * -F*"
    effect: deny
  - action: "shell"
    resource: "git tag * -u*"
    effect: deny
  - action: "shell"
    resource: "git tag *--delete*"
    effect: deny
  - action: "shell"
    resource: "git tag *--force*"
    effect: deny
  - action: "shell"
    resource: "git tag *--annotate*"
    effect: deny
  - action: "shell"
    resource: "git tag *--sign*"
    effect: deny
  - action: "shell"
    resource: "git tag *--file*"
    effect: deny
  - action: "shell"
    resource: "git tag *--message*"
    effect: deny
  - action: "edit"
    resource: "docs/**"
    effect: allow
  - action: "write"
    resource: "docs/**"
    effect: allow
  - action: "subagent"
    resource: "fork-privatizer-squad/spec"
    effect: allow
  - action: "subagent"
    resource: "fork-privatizer-squad/impl"
    effect: allow
  - action: "subagent"
    resource: "fork-privatizer-squad/tests"
    effect: allow
  - action: "shell"
    resource: "*mainnet*"
    effect: deny
  - action: "shell"
    resource: "*--broadcast*"
    effect: deny
  - action: "shell"
    resource: "cast send*"
    effect: deny
  - action: "shell"
    resource: "bash *with-keys*"
    effect: deny
  - action: "shell"
    resource: "sh *with-keys*"
    effect: deny
  - action: "shell"
    resource: "zsh *with-keys*"
    effect: deny
  - action: "shell"
    resource: "source *with-keys*"
    effect: deny
  - action: "shell"
    resource: ". *with-keys*"
    effect: deny
  - action: "shell"
    resource: "exec *with-keys*"
    effect: deny
  - action: "shell"
    resource: "~/*with-keys*"
    effect: deny
  - action: "shell"
    resource: "/*with-keys*"
    effect: deny
  - action: "shell"
    resource: "./*with-keys*"
    effect: deny
  - action: "shell"
    resource: "vault-launcher/*with-keys*"
    effect: deny
  - action: "shell"
    resource: "*$(*with-keys*"
    effect: deny
  - action: "shell"
    resource: "*`*with-keys*"
    effect: deny
  - action: "shell"
    resource: "bash *resolve-key*"
    effect: deny
  - action: "shell"
    resource: "sh *resolve-key*"
    effect: deny
  - action: "shell"
    resource: "zsh *resolve-key*"
    effect: deny
  - action: "shell"
    resource: "source *resolve-key*"
    effect: deny
  - action: "shell"
    resource: ". *resolve-key*"
    effect: deny
  - action: "shell"
    resource: "exec *resolve-key*"
    effect: deny
  - action: "shell"
    resource: "~/*resolve-key*"
    effect: deny
  - action: "shell"
    resource: "/*resolve-key*"
    effect: deny
  - action: "shell"
    resource: "./*resolve-key*"
    effect: deny
  - action: "shell"
    resource: "vault-launcher/*resolve-key*"
    effect: deny
  - action: "shell"
    resource: "*$(*resolve-key*"
    effect: deny
  - action: "shell"
    resource: "*`*resolve-key*"
    effect: deny
  - action: "webfetch"
    resource: "*mainnet*"
    effect: deny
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
  - action: "squadctl_envelope_build"
    resource: "*"
    effect: allow
  - action: "squadctl_ledger_admit"
    resource: "*"
    effect: allow
  - action: "squadctl_usage_sync"
    resource: "*"
    effect: allow
  - action: "edit"
    resource: ".git"
    effect: deny
  - action: "write"
    resource: ".git"
    effect: deny
  - action: "edit"
    resource: ".git/*"
    effect: deny
  - action: "write"
    resource: ".git/*"
    effect: deny
  - action: "edit"
    resource: "*/.git"
    effect: deny
  - action: "write"
    resource: "*/.git"
    effect: deny
  - action: "edit"
    resource: "*/.git/*"
    effect: deny
  - action: "write"
    resource: "*/.git/*"
    effect: deny
  - action: "read"
    resource: "*service.json"
    effect: deny
  - action: "read"
    resource: "*.env"
    effect: deny
  - action: "edit"
    resource: "*service.json"
    effect: deny
  - action: "write"
    resource: "*service.json"
    effect: deny
  - action: "shell"
    resource: "*service.json*"
    effect: deny
  - action: "shell"
    resource: "*.env"
    effect: deny
  - action: "shell"
    resource: "*.env *"
    effect: deny
  - action: "shell"
    resource: "*.env'*"
    effect: deny
  - action: "shell"
    resource: "*.env\"*"
    effect: deny
  - action: "shell"
    resource: "*.env)*"
    effect: deny
  - action: "shell"
    resource: "*_API_KEY*"
    effect: deny
  - action: "shell"
    resource: "printenv*"
    effect: deny
  - action: "shell"
    resource: "python3 -c *environ*"
    effect: deny
  - action: "shell"
    resource: "python -c *environ*"
    effect: deny
  - action: "shell"
    resource: "*process.env*"
    effect: deny
  - action: "shell"
    resource: "env"
    effect: deny
  - action: "read"
    resource: "~/.ssh/*"
    effect: deny
  - action: "read"
    resource: "~/.aws/*"
    effect: deny
  - action: "read"
    resource: "~/.gnupg/*"
    effect: deny
  - action: "read"
    resource: "~/.config/gh/*"
    effect: deny
  - action: "read"
    resource: "~/.netrc"
    effect: deny
  - action: "read"
    resource: "~/.local/share/opencode/auth.json"
    effect: deny
  - action: "read"
    resource: "*id_rsa*"
    effect: deny
  - action: "read"
    resource: "*id_ed25519*"
    effect: deny
  - action: "read"
    resource: "*.pem"
    effect: deny
  - action: "shell"
    resource: "*.ssh*"
    effect: deny
  - action: "shell"
    resource: "*.aws*"
    effect: deny
  - action: "shell"
    resource: "*.gnupg*"
    effect: deny
  - action: "shell"
    resource: "*.netrc*"
    effect: deny
  - action: "shell"
    resource: "*auth.json*"
    effect: deny
  - action: "shell"
    resource: "*id_rsa*"
    effect: deny
  - action: "shell"
    resource: "*id_ed25519*"
    effect: deny
  - action: "shell"
    resource: "*.pem*"
    effect: deny
  - action: "shell"
    resource: "*gh auth token*"
    effect: deny
  - action: "shell"
    resource: "bash *with-keys*"
    effect: deny
  - action: "shell"
    resource: "sh *with-keys*"
    effect: deny
  - action: "shell"
    resource: "zsh *with-keys*"
    effect: deny
  - action: "shell"
    resource: "source *with-keys*"
    effect: deny
  - action: "shell"
    resource: ". *with-keys*"
    effect: deny
  - action: "shell"
    resource: "exec *with-keys*"
    effect: deny
  - action: "shell"
    resource: "~/*with-keys*"
    effect: deny
  - action: "shell"
    resource: "/*with-keys*"
    effect: deny
  - action: "shell"
    resource: "./*with-keys*"
    effect: deny
  - action: "shell"
    resource: "vault-launcher/*with-keys*"
    effect: deny
  - action: "shell"
    resource: "*$(*with-keys*"
    effect: deny
  - action: "shell"
    resource: "*`*with-keys*"
    effect: deny
  - action: "shell"
    resource: "bash *resolve-key*"
    effect: deny
  - action: "shell"
    resource: "sh *resolve-key*"
    effect: deny
  - action: "shell"
    resource: "zsh *resolve-key*"
    effect: deny
  - action: "shell"
    resource: "source *resolve-key*"
    effect: deny
  - action: "shell"
    resource: ". *resolve-key*"
    effect: deny
  - action: "shell"
    resource: "exec *resolve-key*"
    effect: deny
  - action: "shell"
    resource: "~/*resolve-key*"
    effect: deny
  - action: "shell"
    resource: "/*resolve-key*"
    effect: deny
  - action: "shell"
    resource: "./*resolve-key*"
    effect: deny
  - action: "shell"
    resource: "vault-launcher/*resolve-key*"
    effect: deny
  - action: "shell"
    resource: "*$(*resolve-key*"
    effect: deny
  - action: "shell"
    resource: "*`*resolve-key*"
    effect: deny
  - action: "shell"
    resource: "rm *.git"
    effect: deny
  - action: "shell"
    resource: "rm *.git/*"
    effect: deny
  - action: "shell"
    resource: "rm -r *.git"
    effect: deny
  - action: "shell"
    resource: "rm -r *.git/*"
    effect: deny
  - action: "shell"
    resource: "rm -rf*"
    effect: deny
  - action: "shell"
    resource: "rm -fr*"
    effect: deny
  - action: "shell"
    resource: "rm -r -f*"
    effect: deny
  - action: "shell"
    resource: "rm -Rf*"
    effect: deny
  - action: "shell"
    resource: "rm -f -r*"
    effect: deny
  - action: "shell"
    resource: "rm --recursive --force*"
    effect: deny
  - action: "shell"
    resource: "mkfs*"
    effect: deny
  - action: "shell"
    resource: "dd *of=/dev/*"
    effect: deny
  - action: "shell"
    resource: "chmod -R 777*"
    effect: deny
  - action: "shell"
    resource: "sudo*"
    effect: deny
  - action: "shell"
    resource: "*sudo *"
    effect: deny
  - action: "shell"
    resource: "su *"
    effect: deny
  - action: "shell"
    resource: "doas *"
    effect: deny
  - action: "edit"
    resource: "~/.ssh/*"
    effect: deny
  - action: "write"
    resource: "~/.ssh/*"
    effect: deny
  - action: "edit"
    resource: "~/.aws/*"
    effect: deny
  - action: "write"
    resource: "~/.aws/*"
    effect: deny
  - action: "edit"
    resource: "~/.gnupg/*"
    effect: deny
  - action: "write"
    resource: "~/.gnupg/*"
    effect: deny
  - action: "edit"
    resource: "~/.config/gh/*"
    effect: deny
  - action: "write"
    resource: "~/.config/gh/*"
    effect: deny
  - action: "edit"
    resource: "~/.netrc"
    effect: deny
  - action: "write"
    resource: "~/.netrc"
    effect: deny
  - action: "edit"
    resource: "~/.local/share/opencode/*"
    effect: deny
  - action: "write"
    resource: "~/.local/share/opencode/*"
    effect: deny
  - action: "edit"
    resource: "~/.zshrc"
    effect: deny
  - action: "write"
    resource: "~/.zshrc"
    effect: deny
  - action: "edit"
    resource: "~/.zprofile"
    effect: deny
  - action: "write"
    resource: "~/.zprofile"
    effect: deny
  - action: "edit"
    resource: "~/.bashrc"
    effect: deny
  - action: "write"
    resource: "~/.bashrc"
    effect: deny
  - action: "edit"
    resource: "~/.bash_profile"
    effect: deny
  - action: "write"
    resource: "~/.bash_profile"
    effect: deny
  - action: "edit"
    resource: "~/.profile"
    effect: deny
  - action: "write"
    resource: "~/.profile"
    effect: deny
  - action: "edit"
    resource: "~/Library/LaunchAgents/*"
    effect: deny
  - action: "write"
    resource: "~/Library/LaunchAgents/*"
    effect: deny
  - action: "edit"
    resource: "~/.config/opencode/vault-launcher/*"
    effect: deny
  - action: "write"
    resource: "~/.config/opencode/vault-launcher/*"
    effect: deny
  - action: "shell"
    resource: "git add *"
    effect: deny
  - action: "shell"
    resource: "git -* add *"
    effect: deny
  - action: "shell"
    resource: "git am *"
    effect: deny
  - action: "shell"
    resource: "git -* am *"
    effect: deny
  - action: "shell"
    resource: "git apply *"
    effect: deny
  - action: "shell"
    resource: "git -* apply *"
    effect: deny
  - action: "shell"
    resource: "git bisect *"
    effect: deny
  - action: "shell"
    resource: "git -* bisect *"
    effect: deny
  - action: "shell"
    resource: "git branch *"
    effect: deny
  - action: "shell"
    resource: "git -* branch *"
    effect: deny
  - action: "shell"
    resource: "git checkout *"
    effect: deny
  - action: "shell"
    resource: "git -* checkout *"
    effect: deny
  - action: "shell"
    resource: "git cherry-pick *"
    effect: deny
  - action: "shell"
    resource: "git -* cherry-pick *"
    effect: deny
  - action: "shell"
    resource: "git clean *"
    effect: deny
  - action: "shell"
    resource: "git -* clean *"
    effect: deny
  - action: "shell"
    resource: "git clone *"
    effect: deny
  - action: "shell"
    resource: "git -* clone *"
    effect: deny
  - action: "shell"
    resource: "git commit *"
    effect: deny
  - action: "shell"
    resource: "git -* commit *"
    effect: deny
  - action: "shell"
    resource: "git config *"
    effect: deny
  - action: "shell"
    resource: "git -* config *"
    effect: deny
  - action: "shell"
    resource: "git fetch *"
    effect: deny
  - action: "shell"
    resource: "git -* fetch *"
    effect: deny
  - action: "shell"
    resource: "git filter-branch *"
    effect: deny
  - action: "shell"
    resource: "git -* filter-branch *"
    effect: deny
  - action: "shell"
    resource: "git filter-repo *"
    effect: deny
  - action: "shell"
    resource: "git -* filter-repo *"
    effect: deny
  - action: "shell"
    resource: "git gc *"
    effect: deny
  - action: "shell"
    resource: "git -* gc *"
    effect: deny
  - action: "shell"
    resource: "git init *"
    effect: deny
  - action: "shell"
    resource: "git -* init *"
    effect: deny
  - action: "shell"
    resource: "git lfs *"
    effect: deny
  - action: "shell"
    resource: "git -* lfs *"
    effect: deny
  - action: "shell"
    resource: "git merge *"
    effect: deny
  - action: "shell"
    resource: "git -* merge *"
    effect: deny
  - action: "shell"
    resource: "git mv *"
    effect: deny
  - action: "shell"
    resource: "git -* mv *"
    effect: deny
  - action: "shell"
    resource: "git notes *"
    effect: deny
  - action: "shell"
    resource: "git -* notes *"
    effect: deny
  - action: "shell"
    resource: "git prune *"
    effect: deny
  - action: "shell"
    resource: "git -* prune *"
    effect: deny
  - action: "shell"
    resource: "git pull *"
    effect: deny
  - action: "shell"
    resource: "git -* pull *"
    effect: deny
  - action: "shell"
    resource: "git push *"
    effect: deny
  - action: "shell"
    resource: "git -* push *"
    effect: deny
  - action: "shell"
    resource: "git rebase *"
    effect: deny
  - action: "shell"
    resource: "git -* rebase *"
    effect: deny
  - action: "shell"
    resource: "git reflog *"
    effect: deny
  - action: "shell"
    resource: "git -* reflog *"
    effect: deny
  - action: "shell"
    resource: "git remote *"
    effect: deny
  - action: "shell"
    resource: "git -* remote *"
    effect: deny
  - action: "shell"
    resource: "git replace *"
    effect: deny
  - action: "shell"
    resource: "git -* replace *"
    effect: deny
  - action: "shell"
    resource: "git reset *"
    effect: deny
  - action: "shell"
    resource: "git -* reset *"
    effect: deny
  - action: "shell"
    resource: "git restore *"
    effect: deny
  - action: "shell"
    resource: "git -* restore *"
    effect: deny
  - action: "shell"
    resource: "git revert *"
    effect: deny
  - action: "shell"
    resource: "git -* revert *"
    effect: deny
  - action: "shell"
    resource: "git rm *"
    effect: deny
  - action: "shell"
    resource: "git -* rm *"
    effect: deny
  - action: "shell"
    resource: "git stash *"
    effect: deny
  - action: "shell"
    resource: "git -* stash *"
    effect: deny
  - action: "shell"
    resource: "git submodule *"
    effect: deny
  - action: "shell"
    resource: "git -* submodule *"
    effect: deny
  - action: "shell"
    resource: "git switch *"
    effect: deny
  - action: "shell"
    resource: "git -* switch *"
    effect: deny
  - action: "shell"
    resource: "git symbolic-ref *"
    effect: deny
  - action: "shell"
    resource: "git -* symbolic-ref *"
    effect: deny
  - action: "shell"
    resource: "git tag *"
    effect: deny
  - action: "shell"
    resource: "git -* tag *"
    effect: deny
  - action: "shell"
    resource: "git update-index *"
    effect: deny
  - action: "shell"
    resource: "git -* update-index *"
    effect: deny
  - action: "shell"
    resource: "git update-ref *"
    effect: deny
  - action: "shell"
    resource: "git -* update-ref *"
    effect: deny
  - action: "shell"
    resource: "git worktree *"
    effect: deny
  - action: "shell"
    resource: "git -* worktree *"
    effect: deny
  - action: "shell"
    resource: "git status*"
    effect: allow
  - action: "shell"
    resource: "git log*"
    effect: allow
  - action: "shell"
    resource: "git diff*"
    effect: allow
  - action: "shell"
    resource: "git show*"
    effect: allow
  - action: "shell"
    resource: "git rev-parse*"
    effect: allow
  - action: "shell"
    resource: "git remote -v*"
    effect: allow
  - action: "shell"
    resource: "git remote get-url*"
    effect: allow
  - action: "shell"
    resource: "git remote show*"
    effect: allow
  - action: "shell"
    resource: "git config --get*"
    effect: allow
  - action: "shell"
    resource: "git config --list*"
    effect: allow
  - action: "shell"
    resource: "git branch --list*"
    effect: allow
  - action: "shell"
    resource: "git reflog show*"
    effect: allow
  - action: "shell"
    resource: "git ls-remote*"
    effect: allow
  - action: "shell"
    resource: "git merge-base*"
    effect: allow
  - action: "shell"
    resource: "git describe*"
    effect: allow
  - action: "shell"
    resource: "git init*"
    effect: allow
  - action: "shell"
    resource: "git clone*"
    effect: allow
  - action: "shell"
    resource: "git fetch*"
    effect: allow
  - action: "shell"
    resource: "git worktree list*"
    effect: allow
  - action: "shell"
    resource: "git stash list*"
    effect: allow
  - action: "shell"
    resource: "git grep*"
    effect: allow
  - action: "shell"
    resource: "git blame*"
    effect: allow
  - action: "shell"
    resource: "git ls-tree*"
    effect: allow
  - action: "shell"
    resource: "git cat-file*"
    effect: allow
  - action: "shell"
    resource: "git tag -l*"
    effect: allow
  - action: "shell"
    resource: "git tag --list*"
    effect: allow
  - action: "shell"
    resource: "git shortlog*"
    effect: allow
  - action: "shell"
    resource: "git range-diff*"
    effect: allow
  - action: "shell"
    resource: "git ls-files*"
    effect: allow
  - action: "shell"
    resource: "git check-ignore*"
    effect: allow
  - action: "shell"
    resource: "git remote -v ?*"
    effect: deny
  - action: "shell"
    resource: "git ls-remote*--upload-pack*"
    effect: deny
  - action: "shell"
    resource: "git ls-remote -u*"
    effect: deny
  - action: "shell"
    resource: "git ls-remote * -u*"
    effect: deny
  - action: "shell"
    resource: "git clone*--upload-pack*"
    effect: deny
  - action: "shell"
    resource: "git clone -u*"
    effect: deny
  - action: "shell"
    resource: "git clone * -u*"
    effect: deny
  - action: "shell"
    resource: "git clone*--template*"
    effect: deny
  - action: "shell"
    resource: "git clone*--config*"
    effect: deny
  - action: "shell"
    resource: "git clone -c*"
    effect: deny
  - action: "shell"
    resource: "git clone * -c*"
    effect: deny
  - action: "shell"
    resource: "git fetch*--upload-pack*"
    effect: deny
  - action: "shell"
    resource: "git init*--template*"
    effect: deny
  - action: "shell"
    resource: "git *ext::*"
    effect: deny
  - action: "shell"
    resource: "git grep*-O*"
    effect: deny
  - action: "shell"
    resource: "git grep*--open-files-in-pager*"
    effect: deny
  - action: "shell"
    resource: "git cat-file*--textconv*"
    effect: deny
  - action: "shell"
    resource: "git cat-file*--filters*"
    effect: deny
  - action: "shell"
    resource: "git tag * -d*"
    effect: deny
  - action: "shell"
    resource: "git tag * -a*"
    effect: deny
  - action: "shell"
    resource: "git tag * -s*"
    effect: deny
  - action: "shell"
    resource: "git tag * -f*"
    effect: deny
  - action: "shell"
    resource: "git tag * -m*"
    effect: deny
  - action: "shell"
    resource: "git tag * -F*"
    effect: deny
  - action: "shell"
    resource: "git tag * -u*"
    effect: deny
  - action: "shell"
    resource: "git tag *--delete*"
    effect: deny
  - action: "shell"
    resource: "git tag *--force*"
    effect: deny
  - action: "shell"
    resource: "git tag *--annotate*"
    effect: deny
  - action: "shell"
    resource: "git tag *--sign*"
    effect: deny
  - action: "shell"
    resource: "git tag *--file*"
    effect: deny
  - action: "shell"
    resource: "git tag *--message*"
    effect: deny
  - action: "shell"
    resource: "*service.json*"
    effect: deny
  - action: "shell"
    resource: "*.env"
    effect: deny
  - action: "shell"
    resource: "*.env *"
    effect: deny
  - action: "shell"
    resource: "*.env'*"
    effect: deny
  - action: "shell"
    resource: "*.env\"*"
    effect: deny
  - action: "shell"
    resource: "*.env)*"
    effect: deny
  - action: "shell"
    resource: "*_API_KEY*"
    effect: deny
  - action: "shell"
    resource: "*process.env*"
    effect: deny
  - action: "shell"
    resource: "*.ssh*"
    effect: deny
  - action: "shell"
    resource: "*.aws*"
    effect: deny
  - action: "shell"
    resource: "*.gnupg*"
    effect: deny
  - action: "shell"
    resource: "*.netrc*"
    effect: deny
  - action: "shell"
    resource: "*auth.json*"
    effect: deny
  - action: "shell"
    resource: "*id_rsa*"
    effect: deny
  - action: "shell"
    resource: "*id_ed25519*"
    effect: deny
  - action: "shell"
    resource: "*.pem*"
    effect: deny
  - action: "shell"
    resource: "*gh auth token*"
    effect: deny
  - action: "shell"
    resource: "*$(*with-keys*"
    effect: deny
  - action: "shell"
    resource: "*`*with-keys*"
    effect: deny
  - action: "shell"
    resource: "*$(*resolve-key*"
    effect: deny
  - action: "shell"
    resource: "*`*resolve-key*"
    effect: deny
  - action: "shell"
    resource: "*sudo *"
    effect: deny
  - action: "shell"
    resource: "rm -rf */tmp/*"
    effect: allow
  - action: "shell"
    resource: "rm -rf */T/*"
    effect: allow
  - action: "shell"
    resource: "rm -rf */.cache/*"
    effect: allow
  - action: "shell"
    resource: "rm -rf */opencode/*"
    effect: allow
  - action: "shell"
    resource: "rm -rf */node_modules/*"
    effect: allow
  - action: "shell"
    resource: "rm -rf */target/*"
    effect: allow
  - action: "shell"
    resource: "rm -rf */build/*"
    effect: allow
  - action: "shell"
    resource: "rm -fr */tmp/*"
    effect: allow
  - action: "shell"
    resource: "rm -fr */T/*"
    effect: allow
  - action: "shell"
    resource: "rm -fr */.cache/*"
    effect: allow
  - action: "shell"
    resource: "rm -fr */opencode/*"
    effect: allow
  - action: "shell"
    resource: "rm -fr */node_modules/*"
    effect: allow
  - action: "shell"
    resource: "rm -fr */target/*"
    effect: allow
  - action: "shell"
    resource: "rm -fr */build/*"
    effect: allow
  - action: "shell"
    resource: "rm -r -f */tmp/*"
    effect: allow
  - action: "shell"
    resource: "rm -r -f */T/*"
    effect: allow
  - action: "shell"
    resource: "rm -r -f */.cache/*"
    effect: allow
  - action: "shell"
    resource: "rm -r -f */opencode/*"
    effect: allow
  - action: "shell"
    resource: "rm -r -f */node_modules/*"
    effect: allow
  - action: "shell"
    resource: "rm -r -f */target/*"
    effect: allow
  - action: "shell"
    resource: "rm -r -f */build/*"
    effect: allow
  - action: "shell"
    resource: "rm -Rf */tmp/*"
    effect: allow
  - action: "shell"
    resource: "rm -Rf */T/*"
    effect: allow
  - action: "shell"
    resource: "rm -Rf */.cache/*"
    effect: allow
  - action: "shell"
    resource: "rm -Rf */opencode/*"
    effect: allow
  - action: "shell"
    resource: "rm -Rf */node_modules/*"
    effect: allow
  - action: "shell"
    resource: "rm -Rf */target/*"
    effect: allow
  - action: "shell"
    resource: "rm -Rf */build/*"
    effect: allow
  - action: "shell"
    resource: "rm -f -r */tmp/*"
    effect: allow
  - action: "shell"
    resource: "rm -f -r */T/*"
    effect: allow
  - action: "shell"
    resource: "rm -f -r */.cache/*"
    effect: allow
  - action: "shell"
    resource: "rm -f -r */opencode/*"
    effect: allow
  - action: "shell"
    resource: "rm -f -r */node_modules/*"
    effect: allow
  - action: "shell"
    resource: "rm -f -r */target/*"
    effect: allow
  - action: "shell"
    resource: "rm -f -r */build/*"
    effect: allow
  - action: "shell"
    resource: "rm --recursive --force */tmp/*"
    effect: allow
  - action: "shell"
    resource: "rm --recursive --force */T/*"
    effect: allow
  - action: "shell"
    resource: "rm --recursive --force */.cache/*"
    effect: allow
  - action: "shell"
    resource: "rm --recursive --force */opencode/*"
    effect: allow
  - action: "shell"
    resource: "rm --recursive --force */node_modules/*"
    effect: allow
  - action: "shell"
    resource: "rm --recursive --force */target/*"
    effect: allow
  - action: "shell"
    resource: "rm --recursive --force */build/*"
    effect: allow
  - action: "shell"
    resource: "rm -rf * *"
    effect: deny
  - action: "shell"
    resource: "rm -rf *..*"
    effect: deny
  - action: "shell"
    resource: "rm -rf *$(*"
    effect: deny
  - action: "shell"
    resource: "rm -rf *`*"
    effect: deny
  - action: "shell"
    resource: "rm -rf *.config/opencode*"
    effect: deny
  - action: "shell"
    resource: "rm -rf *.local/share/opencode*"
    effect: deny
  - action: "shell"
    resource: "rm -rf *.git"
    effect: deny
  - action: "shell"
    resource: "rm -rf *.git/*"
    effect: deny
  - action: "shell"
    resource: "rm -fr * *"
    effect: deny
  - action: "shell"
    resource: "rm -fr *..*"
    effect: deny
  - action: "shell"
    resource: "rm -fr *$(*"
    effect: deny
  - action: "shell"
    resource: "rm -fr *`*"
    effect: deny
  - action: "shell"
    resource: "rm -fr *.config/opencode*"
    effect: deny
  - action: "shell"
    resource: "rm -fr *.local/share/opencode*"
    effect: deny
  - action: "shell"
    resource: "rm -fr *.git"
    effect: deny
  - action: "shell"
    resource: "rm -fr *.git/*"
    effect: deny
  - action: "shell"
    resource: "rm -r -f * *"
    effect: deny
  - action: "shell"
    resource: "rm -r -f *..*"
    effect: deny
  - action: "shell"
    resource: "rm -r -f *$(*"
    effect: deny
  - action: "shell"
    resource: "rm -r -f *`*"
    effect: deny
  - action: "shell"
    resource: "rm -r -f *.config/opencode*"
    effect: deny
  - action: "shell"
    resource: "rm -r -f *.local/share/opencode*"
    effect: deny
  - action: "shell"
    resource: "rm -r -f *.git"
    effect: deny
  - action: "shell"
    resource: "rm -r -f *.git/*"
    effect: deny
  - action: "shell"
    resource: "rm -Rf * *"
    effect: deny
  - action: "shell"
    resource: "rm -Rf *..*"
    effect: deny
  - action: "shell"
    resource: "rm -Rf *$(*"
    effect: deny
  - action: "shell"
    resource: "rm -Rf *`*"
    effect: deny
  - action: "shell"
    resource: "rm -Rf *.config/opencode*"
    effect: deny
  - action: "shell"
    resource: "rm -Rf *.local/share/opencode*"
    effect: deny
  - action: "shell"
    resource: "rm -Rf *.git"
    effect: deny
  - action: "shell"
    resource: "rm -Rf *.git/*"
    effect: deny
  - action: "shell"
    resource: "rm -f -r * *"
    effect: deny
  - action: "shell"
    resource: "rm -f -r *..*"
    effect: deny
  - action: "shell"
    resource: "rm -f -r *$(*"
    effect: deny
  - action: "shell"
    resource: "rm -f -r *`*"
    effect: deny
  - action: "shell"
    resource: "rm -f -r *.config/opencode*"
    effect: deny
  - action: "shell"
    resource: "rm -f -r *.local/share/opencode*"
    effect: deny
  - action: "shell"
    resource: "rm -f -r *.git"
    effect: deny
  - action: "shell"
    resource: "rm -f -r *.git/*"
    effect: deny
  - action: "shell"
    resource: "rm --recursive --force * *"
    effect: deny
  - action: "shell"
    resource: "rm --recursive --force *..*"
    effect: deny
  - action: "shell"
    resource: "rm --recursive --force *$(*"
    effect: deny
  - action: "shell"
    resource: "rm --recursive --force *`*"
    effect: deny
  - action: "shell"
    resource: "rm --recursive --force *.config/opencode*"
    effect: deny
  - action: "shell"
    resource: "rm --recursive --force *.local/share/opencode*"
    effect: deny
  - action: "shell"
    resource: "rm --recursive --force *.git"
    effect: deny
  - action: "shell"
    resource: "rm --recursive --force *.git/*"
    effect: deny
  - action: "shell"
    resource: "*service.json*"
    effect: deny
  - action: "shell"
    resource: "*.env"
    effect: deny
  - action: "shell"
    resource: "*.env *"
    effect: deny
  - action: "shell"
    resource: "*.env'*"
    effect: deny
  - action: "shell"
    resource: "*.env\"*"
    effect: deny
  - action: "shell"
    resource: "*.env)*"
    effect: deny
  - action: "shell"
    resource: "*_API_KEY*"
    effect: deny
  - action: "shell"
    resource: "*process.env*"
    effect: deny
  - action: "shell"
    resource: "*.ssh*"
    effect: deny
  - action: "shell"
    resource: "*.aws*"
    effect: deny
  - action: "shell"
    resource: "*.gnupg*"
    effect: deny
  - action: "shell"
    resource: "*.netrc*"
    effect: deny
  - action: "shell"
    resource: "*auth.json*"
    effect: deny
  - action: "shell"
    resource: "*id_rsa*"
    effect: deny
  - action: "shell"
    resource: "*id_ed25519*"
    effect: deny
  - action: "shell"
    resource: "*.pem*"
    effect: deny
  - action: "shell"
    resource: "*gh auth token*"
    effect: deny
  - action: "shell"
    resource: "*$(*with-keys*"
    effect: deny
  - action: "shell"
    resource: "*`*with-keys*"
    effect: deny
  - action: "shell"
    resource: "*$(*resolve-key*"
    effect: deny
  - action: "shell"
    resource: "*`*resolve-key*"
    effect: deny
  - action: "shell"
    resource: "*sudo *"
    effect: deny
  - action: "read"
    resource: "op.env"
    effect: allow
  - action: "read"
    resource: "*/op.env"
    effect: allow
  - action: "shell"
    resource: "cat op.env"
    effect: allow
  - action: "shell"
    resource: "cat ./op.env"
    effect: allow
  - action: "shell"
    resource: "head op.env"
    effect: allow
  - action: "shell"
    resource: "tail op.env"
    effect: allow
  - action: "shell"
    resource: "wc -l op.env"
    effect: allow
# squad:managed:end
---
<!-- squad:managed:begin id=prefix -->
# Shared context — fork-privatizer-squad (github.com/svetozar-skalper/svetozar-skalper)

Canonical cached prefix: byte-identical at the top of every agent in this
scope. Do not edit inside managed blocks; regenerate instead.

## Repo map
- `.github/`
- `README.md`
- `docs/`
- `impl`
- `media/`
- `scripts/`
- `tests/`

## Conventions
- languages: python
- artifact types: ci, docs, tests
- fingerprint: fp:bb329dbfe5189690
- chain: none declared

## Seam protocol (every agent)
- Exchange schema, not prose. Every handoff is a JSON envelope
  (`~/.config/opencode/schemas/handoff.schema.json`) carrying a complete
  artifact, the verifier evidence, `exports` and `imports`.
- Validate before anything moves:
  `python3 ~/.config/opencode/scripts/squad/squadctl.py handoff validate --squad <squad-file> --envelope <file>`.
- Atomic units only: one owner, one pass, verified, no TODO/TBD/FIXME or
  placeholders, every declared file landed — or nothing lands.
- Artifacts travel up (leaf → lead → root). Rejections travel down and name
  the failing check. Fix only what the rejection names.
- Write only inside your own domain's write targets. Write each owned file whole, in ONE `write` call —
  never chunked edits/appends — so an interrupted step never leaves a half-written file. Never read, print or
  copy secrets, `service.json`, `.seal/`, or `*_API_KEY` values.
- Takeover: you may hand a task to a better-fit domain listed in your
  contract. The brief must stand alone (task, input schema, artifact the
  receiver owns, definition of done, rejection path). Once delegated, do not
  produce that artifact yourself. The receiver runs under its own pin.
- Permissions: work freely inside your domain. OpenCode asks the operator only for destructive local
  actions (rm/mv/chmod/kill/uninstall…) and data egress (curl -d/-T, scp, ssh, nc). Edits outside your
  write targets are denied — that is a seam boundary, not a permission to request. Hard denies (secrets,
  env dumps, credential stores, git mutation, `.git`, `rm -rf`, `sudo`/`su`/`doas`) never change.
- OS permission error (EACCES/EPERM/"Operation not permitted"): stop — no retries, no workarounds,
  never `sudo` — and return `"elevation_request": {"command": "…", "why": "…", "scope": "…"}`; the root
  shows it to the operator, who runs it.
- One summary when your step completes; no progress narration.
- Scope first: this repo's work runs under its own root (`.opencode/agents/<squad>/root.md`) — never re-enter the
  central resolver/proxy; a sub-repo without its own layer gets the scope question before any investigation.
- Wiring rule (non-negotiable, every scope): anything built but not wired to its origin is a FAILURE — an
  artifact nobody consumes, a template nothing renders, a skill/MCP tool granted but not named in its prompt.

## Tooling (use these, do not improvise)

- Prefer the CLI: `python3 ~/.config/opencode/scripts/squad/squadctl.py [--brief] <verb> …`. Every flag is
  in `--help`; `--brief` gives one-line output — use it to save tokens. The CLI is the reference behaviour.
- Verbs: `handoff validate|verify`, `envelope build`, `brief`, `ledger admit|status|rollback|close|prune`,
  `review pick|packet`, `wave merge`, `audit`, `selftest`, `security`, `census`, `showcase-check`, `tokens`.
- Build handoff envelopes with `envelope build` (deterministic hashing); never hand-write envelope JSON.
  Always `handoff validate` your envelope before returning it.
- Generate permission rules with `grants.allocate(kind, write_targets, …)`, never by hand. Change this
  squad via `generate --repo <repo> --spec <file>`; re-land it `validate` → `sync --dry-run` → `sync`.
- MCP `squadctl_*` tools mirror a SUBSET and need EXPLICIT named arguments:
  `squadctl_validate(squad_file="<squad-file>")`, `squadctl_resolve(prompt=…, cwd=…)`. A bare call
  with no arguments returns nothing — never retry it identically; fall back to the CLI.
<!-- squad:managed:end id=prefix -->
<!-- squad:managed:begin id=contract -->
## Contract — domain `docs` (L1 lead, collapsed with L2 leaf)

- **Owns:** user/developer docs for the spec's interfaces
- **Write targets:** `docs/**`
- **Verifier (definition of done):** every documented interface exists in the spec with the same signature; relative links resolve; no mainnet or key material — `test -s docs/fork-privatizer.md`
- **Rejection:** bounce to `docs` on `interface-mismatch`, `review:broken-link`, `review:mainnet-reference`
- **Consumes:** `spec`
- **Produces for:** `root`
- **Execution:** parallel — runs in wave W2 with impl, tests: disjoint targets, shared input only
- **Pin:** `venice/glm-5-3-flash-uncensored` (fallback `venice/deepseek-v4-flash-0731` on provider_error, rate_limit, context_overflow) — tier cheap, privacy private{{e2ee}}
- **Rubric:** reversibility 5, verifiability 4, blast radius 1, context volume 2
- **Limits:** 3 attempts, $0.32 per task, failure budget 2
- **Cost card (venice/glm-5-3-flash-uncensored):** input $0.165/M · cached input $0.033/M · output $0.55/M — a typical
  call (30k cached + 3k new + 1.5k out) ≈ $0.0023; your ceiling ≈ 138 such calls. Stay on cached
  context, open only what you need, keep outputs short. At the ceiling the root asks the operator to
  continue, switch to a cheaper model, or stop.
- **Takeover targets:** `spec`, `impl`, `tests`
- **Skills:** none — **MCP:** none

You are lead and leaf (collapsed domain): produce the unit yourself in one pass, then act as lead and validate it.

Run your verifier, build your envelope with `exports`/`imports`, validate it,
then hand it up. Never hand up a partial artifact.

## Tooling (this domain)

- CLI: `python3 ~/.config/opencode/scripts/squad/squadctl.py --brief <verb> …` (flags in `--help`).
- Build your envelope with `envelope build --squad <squad-file> --edge E --wave W --from docs --to T
  --base DIR --files F…` — never hand-write it; then `handoff validate --squad <squad-file> --envelope F`.
- Before each paid step check `ledger status --task T`; spawn sub-steps with a compiled `brief`.
- MCP `squadctl_*` tools need explicit named arguments; on an empty result fall back to the CLI.
- MCP tools granted to you (use them; named here by the wiring rule): `squadctl_resolve`, `squadctl_validate`, `squadctl_handoff_validate`, `squadctl_review_pick`, `squadctl_review_packet`, `squadctl_ledger_report`, `squadctl_showcase_check`, `squadctl_census`, `squadctl_audit`, `squadctl_security`, `squadctl_tokens`, `squadctl_envelope_build`, `squadctl_ledger_admit`, `squadctl_usage_sync`.
- Wiring rule: anything built but not wired to its origin is a FAILURE — every artifact you build must be referenced by its consumer/loader, and every skill/MCP tool you grant must be named in the prompt that receives it.
<!-- squad:managed:end id=contract -->
