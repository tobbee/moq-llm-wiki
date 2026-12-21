#!/usr/bin/env python3
"""GitHub activity in an update window, for every repository the wiki tracks.

    python3 -I tools/gh_activity.py --since 2026-12-14T12:00:00Z
    python3 -I tools/gh_activity.py --since 2026-12-14T12:00:00Z --only wg --comments

For each repository: PRs merged in the window (with +/- lines), commits that
reached the default branch without a GitHub merge (some repositories land PRs
through a merge queue that closes them instead), issues and PRs created, closed
or updated in it, and releases published in it. Also the
interop runner's last 20 merged PRs (sorted by merge time) and open PRs, the
google/quiche commits under quiche/quic/moqt, and this wiki's own open issues
AND open PRs, which are listed whatever the window.

A repository with nothing in the window prints "no activity"; one whose query
failed prints "ERROR", so a quiet repository is never mistaken for an unchecked
one. Needs an authenticated `gh`. Keep the repository lists in step with the
GitHub sections of CLAUDE.md.
"""
import argparse
import datetime
import json
import re
import subprocess
import sys
import time

GROUPS = {
    "wg": ["moq-wg/moq-transport", "moq-wg/msf", "moq-wg/loc", "moq-wg/secure-objects",
           "moq-wg/privacy-pass", "moq-wg/cmsf", "moq-wg/catalog-format", "moq-wg/moq-operations"],
    "impl": ["moq-dev/moq", "cloudflare/moq-rs", "video-dev/moq-js", "moqtail/moqtail",
             "birneee/quiche_moq", "Eyevinn/moqlivemock", "Eyevinn/warp-player",
             "Eyevinn/moqtransport", "Eyevinn/locmaf", "Eyevinn/locmaf-id"],
    "quiche": ["google/quiche"],
    "runner": ["englishm/moq-interop-runner"],
    "wiki": ["tobbee/moq-llm-wiki"],
}
QUICHE_PATH = "quiche/quic/moqt"
ERRORS = []


class GhError(Exception):
    pass


def gh(args):
    # GitHub answers 502/503/504 now and then; try such a call up to three times.
    for attempt in range(3):
        r = subprocess.run(["gh"] + args, capture_output=True, text=True)
        if r.returncode == 0:
            return r.stdout
        msg = (r.stderr or r.stdout).strip()
        if attempt < 2 and re.search(r"HTTP 50[234]", msg):
            time.sleep(5 * (attempt + 1))
            continue
        raise GhError(msg.splitlines()[-1] if msg else f"exit {r.returncode}")


def decode_all(text):
    """gh api --paginate prints one JSON array per page; join them."""
    out, i, dec = [], 0, json.JSONDecoder()
    text = text.strip()
    while i < len(text):
        obj, j = dec.raw_decode(text, i)
        out.extend(obj if isinstance(obj, list) else [obj])
        i = j
        while i < len(text) and text[i].isspace():
            i += 1
    return out


def api(path, paginate=False):
    return decode_all(gh(["api"] + (["--paginate"] if paginate else []) + [path]))


def ts(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00")) if s else None


def short(s):
    return ts(s).strftime("%m-%d %H:%M") if s else "-"


def one_line(s, n):
    s = re.sub(r"\s+", " ", s or "").strip()
    return s if len(s) <= n else s[: n - 1] + "…"


def section(title):
    print(f"\n## {title}")


def merged_prs(repo, since):
    return json.loads(gh(["pr", "list", "-R", repo, "--state", "merged", "--search", f"merged:>={since}",
                          "--limit", "1000", "--json", "number,title,author,additions,deletions,mergedAt"]))


def releases(repo, since_dt):
    return [r for r in api(f"repos/{repo}/releases?per_page=30")
            if r.get("published_at") and ts(r["published_at"]) >= since_dt]


def items(repo, since):
    return api(f"repos/{repo}/issues?state=all&since={since}&per_page=100", paginate=True)


def branch_commits(repo, since):
    try:
        return api(f"repos/{repo}/commits?since={since}&per_page=100", paginate=True)
    except GhError as e:
        if "Git Repository is empty" in str(e):  # HTTP 409: nothing pushed yet
            return []
        raise


def net_diff(repo, commits):
    """Net +/- lines over the window: oldest commit's parent ... newest commit."""
    parents = commits[-1].get("parents") or []
    if not parents:
        return None
    cmp = api(f"repos/{repo}/compare/{parents[0]['sha']}...{commits[0]['sha']}")[0]
    files = cmp.get("files", [])
    add = sum(f.get("additions", 0) for f in files)
    dele = sum(f.get("deletions", 0) for f in files)
    return add, dele, len(files), len(files) >= 300


PR_REF = re.compile(r"\(#(\d+)\)\s*$|^Merge pull request #(\d+)\b")


def pr_ref(subject):
    m = PR_REF.search(subject)
    return int(m.group(1) or m.group(2)) if m else None


def merged_branch_shas(repo, commits, merged_nums):
    """Commits a merge commit of a merged PR brought in (second parent side)."""
    shas = set()
    for c in commits:
        parents = c.get("parents") or []
        if len(parents) >= 2 and pr_ref(c["commit"]["message"].splitlines()[0]) in merged_nums:
            cmp = api(f"repos/{repo}/compare/{parents[0]['sha']}...{parents[1]['sha']}")[0]
            shas.update(x["sha"] for x in cmp.get("commits", []))
    return shas


def print_comments(repo, it, since, since_dt, n):
    num = it["number"]
    try:
        for c in api(f"repos/{repo}/issues/{num}/comments?since={since}&per_page=100", paginate=True):
            if ts(c["created_at"]) >= since_dt:
                print(f"      comment {short(c['created_at'])} {c['user']['login']}: {one_line(c['body'], n)}")
        if "pull_request" in it:
            for r in api(f"repos/{repo}/pulls/{num}/reviews?per_page=100", paginate=True):
                if r.get("submitted_at") and ts(r["submitted_at"]) >= since_dt:
                    body = one_line(r.get("body"), n)
                    print(f"      review {short(r['submitted_at'])} {r['user']['login']} {r['state']}" + (f": {body}" if body else ""))
            for c in api(f"repos/{repo}/pulls/{num}/comments?since={since}&per_page=100", paginate=True):
                if ts(c["created_at"]) >= since_dt:
                    where = f"{c.get('path')}:{c.get('line') or c.get('original_line')}"
                    print(f"      review-comment {short(c['created_at'])} {c['user']['login']} [{where}]: {one_line(c['body'], n)}")
    except GhError as e:
        ERRORS.append(f"{repo}#{num} comments: {e}")
        print(f"      ERROR reading comments: {e}")


def repo_report(repo, since, since_dt, args, with_comments):
    print(f"\n### {repo}")
    try:
        merged = merged_prs(repo, since)
        rels = releases(repo, since_dt)
        its = items(repo, since)
        commits = branch_commits(repo, since)
    except GhError as e:
        ERRORS.append(f"{repo}: {e}")
        print(f"ERROR: {e}")
        return
    merged_nums = {p["number"] for p in merged}
    # Commits on the default branch whose PR was not merged through GitHub
    # (a merge queue lands the squash commit and closes the PR).
    # Commits of a PR merged with a merge commit are part of that merge.
    try:
        in_merges = merged_branch_shas(repo, commits, merged_nums)
    except GhError as e:
        ERRORS.append(f"{repo} merge commits: {e}")
        print(f"ERROR reading merge commits: {e}")
        in_merges = set()
    landed = []
    for c in commits:
        subject = c["commit"]["message"].splitlines()[0]
        n = pr_ref(subject)
        if n not in merged_nums and c["sha"] not in in_merges:
            landed.append((c, subject, n))
    landed_nums = {n for _, _, n in landed if n}
    rest = [i for i in its if i["number"] not in merged_nums and i["number"] not in landed_nums]
    if not merged and not rels and not rest and not commits:
        print("no activity")
        return
    if rels:
        for r in rels:
            pre = " (pre-release)" if r.get("prerelease") else ""
            print(f"release {r['tag_name']}{pre} {short(r['published_at'])}" + (f" — {r['name']}" if r.get("name") and r["name"] != r["tag_name"] else ""))
    if merged:
        add = sum(p["additions"] for p in merged)
        dele = sum(p["deletions"] for p in merged)
        authors = {}
        for p in merged:
            authors[p["author"]["login"]] = authors.get(p["author"]["login"], 0) + 1
        top = ", ".join(f"{a} {n}" for a, n in sorted(authors.items(), key=lambda x: -x[1])[:5])
        print(f"merged: {len(merged)} PRs, +{add}/−{dele} ({top})")
        shown = merged if args.all or len(merged) <= args.max else sorted(merged, key=lambda p: -(p["additions"] + p["deletions"]))[: args.max]
        for p in sorted(shown, key=lambda p: p["mergedAt"]):
            print(f"  #{p['number']} {short(p['mergedAt'])} +{p['additions']}/−{p['deletions']} {p['author']['login']}: {one_line(p['title'], 110)}")
        if len(shown) < len(merged):
            print(f"  … {len(merged) - len(shown)} smaller merges not shown (--all lists every one)")
    if landed:
        authors = {}
        for c, _, _ in landed:
            a = (c.get("author") or {}).get("login") or c["commit"]["author"]["name"]
            authors[a] = authors.get(a, 0) + 1
        top = ", ".join(f"{a} {n}" for a, n in sorted(authors.items(), key=lambda x: -x[1])[:5])
        line = f"landed without a GitHub merge: {len(landed)} commits on the default branch ({top})"
        try:
            nd = net_diff(repo, commits)
            if nd:
                line += f"; net diff over the window +{nd[0]}/−{nd[1]} in {nd[2]}{'+' if nd[3] else ''} files"
        except GhError as e:
            line += f"; net diff unavailable ({e})"
        print(line)
        shown = landed if args.all else landed[: args.max]
        for c, subject, _ in shown:
            print(f"  {c['sha'][:8]} {short(c['commit']['committer']['date'])}: {one_line(subject, 120)}")
        if len(shown) < len(landed):
            print(f"  … {len(landed) - len(shown)} older commits not shown (--all lists every one)")
    if rest:
        print(f"issues/PRs touched: {len(rest)}")
        rest.sort(key=lambda i: i["updated_at"], reverse=True)
        shown = rest if args.all else rest[: args.max]
        for i in shown:
            kind = "PR" if "pull_request" in i else "issue"
            tags = []
            if ts(i["created_at"]) >= since_dt:
                tags.append("NEW")
            merged_at = (i.get("pull_request") or {}).get("merged_at")
            if merged_at and ts(merged_at) >= since_dt:
                tags.append("MERGED")  # merged too recently for the search index
            elif i.get("closed_at") and ts(i["closed_at"]) >= since_dt:
                tags.append("CLOSED")
            tag = " ".join(tags) or "updated"
            print(f"  {kind} #{i['number']} [{tag}, {i['state']}] {i['user']['login']}: {one_line(i['title'], 100)}"
                  f" (created {short(i['created_at'])}, updated {short(i['updated_at'])}, {i['comments']} comments)")
            if with_comments:
                print_comments(repo, i, since, since_dt, args.body_chars)
        if len(shown) < len(rest):
            print(f"  … {len(rest) - len(shown)} more not shown (--all lists every one)")


def quiche_report(since, since_dt):
    repo = GROUPS["quiche"][0]
    print(f"\n### {repo} ({QUICHE_PATH})")
    try:
        commits = api(f"repos/{repo}/commits?path={QUICHE_PATH}&since={since}&per_page=100", paginate=True)
    except GhError as e:
        ERRORS.append(f"{repo}: {e}")
        print(f"ERROR: {e}")
        return
    if not commits:
        print("no activity")
    for c in commits:
        a = c["commit"]["author"]
        print(f"  {c['sha'][:8]} {short(a['date'])} {a['name']}: {one_line(c['commit']['message'].splitlines()[0], 110)}")


def runner_extra(since_dt):
    repo = GROUPS["runner"][0]
    try:
        merged = json.loads(gh(["pr", "list", "-R", repo, "--state", "merged", "--limit", "20",
                                "--json", "number,title,author,mergedAt"]))
        opened = json.loads(gh(["pr", "list", "-R", repo, "--state", "open", "--limit", "100",
                                "--json", "number,title,author,createdAt,updatedAt"]))
    except GhError as e:
        ERRORS.append(f"{repo} PR lists: {e}")
        print(f"ERROR: {e}")
        return
    print("last 20 merged PRs, by merge time (* = in window):")
    for p in sorted(merged, key=lambda p: p["mergedAt"], reverse=True):
        star = "*" if ts(p["mergedAt"]) >= since_dt else " "
        print(f" {star}#{p['number']} {short(p['mergedAt'])} {p['author']['login']}: {one_line(p['title'], 100)}")
    print(f"open PRs: {len(opened)}" + ("" if opened else " (none)"))
    for p in opened:
        print(f"  #{p['number']} {p['author']['login']}: {one_line(p['title'], 100)} (created {short(p['createdAt'])}, updated {short(p['updatedAt'])})")


def wiki_extra():
    repo = GROUPS["wiki"][0]
    try:
        iss = json.loads(gh(["issue", "list", "-R", repo, "--state", "open", "--limit", "100",
                             "--json", "number,title,author,createdAt,updatedAt"]))
        prs = json.loads(gh(["pr", "list", "-R", repo, "--state", "open", "--limit", "100",
                             "--json", "number,title,author,createdAt,updatedAt,files"]))
    except GhError as e:
        ERRORS.append(f"{repo} open lists: {e}")
        print(f"ERROR: {e}")
        return
    print(f"OPEN issues: {len(iss)}" + ("" if iss else " (none)"))
    for i in iss:
        print(f"  issue #{i['number']} {i['author']['login']}: {one_line(i['title'], 100)} (created {short(i['createdAt'])}, updated {short(i['updatedAt'])})")
    print(f"OPEN PRs: {len(prs)}" + ("" if prs else " (none)"))
    for p in prs:
        files = ", ".join(f["path"] for f in p.get("files", [])[:8])
        print(f"  PR #{p['number']} {p['author']['login']}: {one_line(p['title'], 100)} (created {short(p['createdAt'])}, updated {short(p['updatedAt'])})")
        if files:
            print(f"    files: {files} — avoid editing these pages on main while the PR is open")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--since", required=True, help="window start, ISO 8601 UTC, e.g. 2026-12-14T12:00:00Z")
    ap.add_argument("--only", default="wg,impl,quiche,runner,wiki", help="comma-separated groups: " + ",".join(GROUPS))
    ap.add_argument("--comments", nargs="?", const="wg,wiki", default="",
                    help="also print comments and reviews made in the window, for these groups (default when given: wg,wiki)")
    ap.add_argument("--max", type=int, default=25, help="items listed per repository before truncating (default 25)")
    ap.add_argument("--all", action="store_true", help="list every item, no truncation")
    ap.add_argument("--body-chars", type=int, default=500, help="characters of each comment body to print")
    args = ap.parse_args()
    since_dt = ts(args.since)
    if since_dt is None or since_dt.tzinfo is None:
        ap.error("--since needs a time zone, e.g. 2026-12-14T12:00:00Z")
    since = since_dt.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    groups = [g.strip() for g in args.only.split(",") if g.strip()]
    comment_groups = {g.strip() for g in args.comments.split(",") if g.strip()}
    for g in groups + list(comment_groups):
        if g not in GROUPS:
            ap.error(f"unknown group {g!r}; groups are {', '.join(GROUPS)}")

    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    print(f"# GitHub activity {since} → {now}")
    titles = {"wg": "moq-wg", "impl": "Implementations", "quiche": "google/quiche MoQT",
              "runner": "Interop runner", "wiki": "This wiki (tobbee/moq-llm-wiki)"}
    for g in groups:
        section(titles[g])
        if g == "quiche":
            quiche_report(since, since_dt)
            continue
        if g == "wiki":
            wiki_extra()
        for repo in GROUPS[g]:
            repo_report(repo, since, since_dt, args, g in comment_groups)
        if g == "runner":
            runner_extra(since_dt)

    print(f"\n# {'ERRORS: ' + str(len(ERRORS)) if ERRORS else 'All queries succeeded.'}")
    for e in ERRORS:
        print(f"- {e}")
    return 1 if ERRORS else 0


if __name__ == "__main__":
    sys.exit(main())
