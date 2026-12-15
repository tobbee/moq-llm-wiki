Update the MOQ wiki. Follow the Update Workflow in CLAUDE.md, every step, using the helper scripts in `tools/` that it names, and write the log entry in the format CLAUDE.md gives.

This is the unattended nightly run. On top of CLAUDE.md:

- Slack tools are not available here. Write `Slack: not checked (no Slack access in this run)` in Sources, and never describe Slack as quiet.
- Take each source's window from the newest log entry that checked that source. Early in a month that entry may be in the previous month's `wiki/log-YYYY-MM.md`.
- This wiki's own issues and PRs: report them in the log entry. You may correct a page after checking the claim against its source, unless an open PR already changes that page. When you comment on or close an issue, add a line saying it was processed automatically by the Claude-powered nightly wiki update, so it doesn't read as the owner's reply. Do not merge, close or push to pull requests; leave them for the owner.
- After writing the log entry, run `python3 -I tools/rotate_log.py`.
- Stage with `git add -u`, plus any genuinely new file by explicit path; never `git add -A` or a directory. Commit with `git commit -m "..."`. No Co-Authored-By or session trailers. If a pre-commit hook fails, fix what it reports; never use `--no-verify`.
- Do not push and do not rebase: the wrapper script does both after you finish.
