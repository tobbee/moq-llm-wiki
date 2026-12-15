#!/bin/bash
# Nightly MOQ wiki update, started by a launchd agent (see scripts/README.md).
#
# 1. Checks auth (the Claude token file and gh) and that main is clean.
# 2. Rebases local main onto origin/main.
# 3. Runs Claude Code headless with scripts/update-prompt.md; Claude commits.
# 4. Rebases the new commits onto origin/main again and pushes them.
#    Never force-pushes. If the push fails, the commits stay local and the
#    next run rebases and pushes them.
#
# Exit codes: 0 done (pushed, or nothing to push); 1 git problem (see the log);
# 2 Claude exited with an error; 75 another run holds the lock;
# 78 auth preflight failed.

set -euo pipefail

WIKI_DIR="$(cd "$(dirname "$0")/.." && pwd)"
LOG_FILE="$WIKI_DIR/scripts/update.log"
PROMPT_FILE="$WIKI_DIR/scripts/update-prompt.md"
TOKEN_FILE="${WIKI_TOKEN_FILE:-$HOME/.claude/wiki-automation-token}"
LOCK_DIR="${TMPDIR:-/tmp}/moq-wiki-update.lock"
ALLOWED_TOOLS="Bash,Read,Write,Edit,Glob,Grep,WebFetch,WebSearch,mcp__claude_ai_Slack__slack_read_channel,mcp__claude_ai_Slack__slack_read_thread,mcp__claude_ai_Slack__slack_search_public"

# launchd starts jobs with a bare PATH. claude, gh, node/npx (pre-push build)
# and pre-commit (from the repo's venv) must all be found.
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:$WIKI_DIR/.venv/bin:$WIKI_DIR/venv/bin:/usr/bin:/bin:/usr/sbin:/sbin"

exec >> "$LOG_FILE" 2>&1
say() { echo "[$(date -u +%Y-%m-%dT%H:%M:%SZ)] $*"; }

say "=== MOQ wiki update starting ==="

# One run at a time; a lock older than six hours is left over from a crash.
if [ -d "$LOCK_DIR" ] && [ -n "$(find "$LOCK_DIR" -maxdepth 0 -mmin +360)" ]; then
  say "removing stale lock $LOCK_DIR"
  rmdir "$LOCK_DIR"
fi
if ! mkdir "$LOCK_DIR" 2>/dev/null; then
  say "another run holds $LOCK_DIR; exiting"
  exit 75
fi
trap 'rmdir "$LOCK_DIR" 2>/dev/null || true' EXIT

# --- Auth preflight -----------------------------------------------------------
if [ ! -s "$TOKEN_FILE" ]; then
  say "auth: $TOKEN_FILE is missing or empty (create it with 'claude setup-token')"
  exit 78
fi
CLAUDE_CODE_OAUTH_TOKEN="$(tr -d '[:space:]' < "$TOKEN_FILE")"
export CLAUDE_CODE_OAUTH_TOKEN
unset ANTHROPIC_API_KEY  # use the subscription token, never an API key
if ! out="$(claude -p "Reply with the single word OK." 2>&1)" || [[ "$out" != *OK* ]]; then
  say "auth: claude preflight failed: $out"
  exit 78
fi
if ! gh auth status >/dev/null 2>&1; then
  say "auth: gh is not logged in (run 'gh auth login')"
  exit 78
fi

# --- Sync ---------------------------------------------------------------------
cd "$WIKI_DIR"
branch="$(git symbolic-ref --short HEAD 2>/dev/null || true)"
if [ "$branch" != main ]; then
  say "not on main (on '${branch:-detached HEAD}'); exiting"
  exit 1
fi

tree_clean() { git diff --quiet && git diff --cached --quiet; }

sync_main() {
  if ! git fetch -q origin main; then
    say "git fetch failed"
    return 1
  fi
  if ! git rebase -q origin/main; then
    git rebase --abort 2>/dev/null || true
    say "rebase onto origin/main failed; resolve by hand"
    return 1
  fi
}

if ! tree_clean; then
  say "tracked files have uncommitted changes; exiting (fix by hand):"
  git status --short
  exit 1
fi
sync_main || exit 1
say "main at $(git log --oneline -1)"

# --- Update -------------------------------------------------------------------
say "running claude"
if ! claude -p --allowedTools "$ALLOWED_TOOLS" < "$PROMPT_FILE"; then
  say "claude exited with an error; not pushing"
  exit 2
fi

if ! tree_clean; then
  say "the run left uncommitted changes; not pushing (fix by hand):"
  git status --short
  exit 1
fi
untracked="$(git ls-files --others --exclude-standard -- wiki)"
if [ -n "$untracked" ]; then
  say "warning: untracked files under wiki/ were not committed:"
  echo "$untracked"
fi

# --- Push ---------------------------------------------------------------------
if [ "$(git rev-list --count origin/main..HEAD)" -eq 0 ]; then
  say "no new commits"
  say "=== done ==="
  exit 0
fi
for attempt in 1 2; do
  sync_main || exit 1
  commits="$(git log --oneline origin/main..HEAD)"
  if git push -q origin HEAD:main; then
    say "pushed:"
    echo "$commits"
    say "=== done ==="
    exit 0
  fi
  say "push attempt $attempt failed"
done
say "push failed twice; the commits stay local and the next run retries"
exit 1
