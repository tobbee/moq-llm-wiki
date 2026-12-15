# Nightly update scripts

A launchd agent on an always-on Mac updates the wiki every night. Manual runs
("update the wiki" in Claude Code) follow the same Update Workflow in CLAUDE.md.

## Files

- `update-wiki.sh` — what launchd runs. It checks auth, rebases `main` onto
  `origin/main`, runs Claude Code headless with the prompt, then rebases and
  pushes the commits Claude made. It never force-pushes.
- `update-prompt.md` — the prompt. It points to the Update Workflow in CLAUDE.md
  and adds only the rules for unattended runs, so the two cannot drift apart.
- `update.log`, `launchd.log` — run logs (gitignored).

Exit codes of `update-wiki.sh`:

| Code | Meaning |
|------|---------|
| 0 | Done: pushed, or nothing to push |
| 1 | Git problem: not on `main`, uncommitted changes, rebase or push failed (see `update.log`) |
| 2 | Claude exited with an error; nothing pushed |
| 75 | Another run holds the lock |
| 78 | Auth preflight failed: token file missing, Claude rejected it, or `gh` not logged in |

## Setup on the nightly host

1. Clone the repository, run `npm ci`, and install the hooks:
   `python3 -m venv .venv && .venv/bin/pip install pre-commit && .venv/bin/pre-commit install`.
   The pre-push hook builds the site, so `node_modules` must be present.
2. Create a long-lived token with `claude setup-token` and save it as
   `~/.claude/wiki-automation-token` (mode 600). The script exports it as
   `CLAUDE_CODE_OAUTH_TOKEN`, so runs use the subscription. Claude.ai connectors,
   Slack among them, are not available under this token, so nightly entries say
   `Slack: not checked` and a manual run backfills Slack.
3. Log in to `gh` (`gh auth login`) with push access to the repository.
4. Install the agent as `~/Library/LaunchAgents/com.tobbe.moq-wiki-update.plist`
   (adjust the paths) and load it with
   `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.tobbe.moq-wiki-update.plist`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>com.tobbe.moq-wiki-update</string>
  <key>ProgramArguments</key>
  <array>
    <string>/bin/bash</string>
    <string>/Users/YOU/proj/github/tobbee/moq-llm-wiki/scripts/update-wiki.sh</string>
  </array>
  <key>StartCalendarInterval</key>
  <dict><key>Hour</key><integer>3</integer><key>Minute</key><integer>0</integer></dict>
  <key>StandardOutPath</key><string>/Users/YOU/proj/github/tobbee/moq-llm-wiki/scripts/launchd.log</string>
  <key>StandardErrorPath</key><string>/Users/YOU/proj/github/tobbee/moq-llm-wiki/scripts/launchd.log</string>
</dict>
</plist>
```

If the Mac is asleep at 03:00, launchd runs the job when it wakes.

## Day to day

```bash
launchctl list | grep moq-wiki                                    # last exit code
launchctl kickstart gui/$(id -u)/com.tobbe.moq-wiki-update        # run now
tail -50 scripts/update.log                                       # what happened
```

## Moving from the old untracked copies

Until December 2026, `scripts/` was gitignored and each machine kept its own
copy. On a host that still has those copies:

1. Save them for comparison: `cp scripts/update-wiki.sh ~/update-wiki.sh.old` and
   the same for `update-prompt.md`.
2. `git fetch origin` and `git status`. If `main` has commits that were never
   pushed, rebase them (`git rebase origin/main`) and push them; otherwise
   `git merge --ff-only origin/main`. Git replaces the ignored copies with the
   tracked files.
3. Compare the saved copies with the tracked ones (`diff ~/update-wiki.sh.old
   scripts/update-wiki.sh`), especially the token handling, then start a test run
   with `launchctl kickstart` and read `update.log`.
