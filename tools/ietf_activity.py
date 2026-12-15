#!/usr/bin/env python3
"""IETF activity in an update window: Datatracker revisions and the moq mailing list.

    python3 -I tools/ietf_activity.py --since 2026-12-14T12:00:00Z [--bodies]
    python3 -I tools/ietf_activity.py msg https://mailarchive.ietf.org/arch/msg/moq/<id>/

Datatracker: every new revision since the window start of a document whose name
contains "moq", split into WG drafts (draft-ietf-moq-*), individual drafts and
meeting materials (slides, minutes, agendas, chat logs, polls, bluesheets,
recordings).

Mailing list: messages on the archive's browse page dated on or after the
window's start day (the archive shows dates only), with sender, subject and
link; --bodies prints each message's text as well. If even the oldest message on
the page is inside the window, the page may not reach back far enough, and the
script says so.

`msg` prints one archived message as text. Standard library plus `curl`, which
uses the system's certificate store (python.org builds of Python ship without one).
"""
import argparse
import datetime
import html
import json
import re
import subprocess
import sys

DT_API = "https://datatracker.ietf.org/api/v1/doc/docevent/"
ARCHIVE = "https://mailarchive.ietf.org"
BROWSE = ARCHIVE + "/arch/browse/moq/"
MATERIALS = ("slides-", "minutes-", "agenda-", "chatlog-", "polls-", "bluesheets-", "recording-", "narrativeminutes-")


def get(url, timeout=60):
    r = subprocess.run(["curl", "-fsSL", "--max-time", str(timeout), "-A", "moq-llm-wiki-tools", url],
                       capture_output=True)
    if r.returncode != 0:
        raise RuntimeError(f"curl {url}: exit {r.returncode} {r.stderr.decode(errors='replace').strip()}")
    return r.stdout.decode("utf-8", errors="replace")


def parse_ts(s):
    d = datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))
    return d if d.tzinfo else d.replace(tzinfo=datetime.timezone.utc)


def text_of(fragment):
    fragment = re.sub(r"<br\s*/?>", "\n", fragment)
    return html.unescape(re.sub(r"<[^>]+>", "", fragment)).strip()


def datatracker(since_dt):
    url = (f"{DT_API}?format=json&limit=500&type=new_revision"
           f"&time__gte={since_dt.strftime('%Y-%m-%dT%H:%M:%S')}")
    events, total = [], None
    while url:
        page = json.loads(get(url))
        total = page["meta"]["total_count"] if total is None else total
        events += page["objects"]
        nxt = page["meta"].get("next")
        url = ("https://datatracker.ietf.org" + nxt) if nxt else None
    groups = {"WG drafts": [], "Individual drafts": [], "Meeting materials": [], "Other": []}
    for e in events:
        name = e["doc"].rstrip("/").rsplit("/", 1)[-1]
        if "moq" not in name or parse_ts(e["time"]) < since_dt:
            continue
        if name.startswith("draft-ietf-moq-"):
            g = "WG drafts"
        elif name.startswith("draft-"):
            g = "Individual drafts"
        elif name.startswith(MATERIALS):
            g = "Meeting materials"
        else:
            g = "Other"
        groups[g].append((e["time"], name, text_of(e.get("desc", ""))))
    print(f"## Datatracker: {total} new_revision events since {since_dt:%Y-%m-%d %H:%M} UTC; "
          f"{sum(len(v) for v in groups.values())} for MoQ documents")
    for g, rows in groups.items():
        if not rows:
            print(f"{g}: none")
            continue
        print(f"{g} ({len(rows)}):")
        for t, name, desc in sorted(rows):
            print(f"  {t[:16].replace('T', ' ')}  {name}" + (f" — {desc[:120]}" if desc else ""))


def message_text(url):
    page = get(url if url.startswith("http") else ARCHIVE + url)
    m = re.search(r'<div class="msg-payload">(.*?)</div>', page, re.S)
    body = m.group(1) if m else page
    pre = re.search(r"<pre[^>]*>(.*?)</pre>", body, re.S)
    return text_of(pre.group(1) if pre else body)


def mailing_list(since_dt, bodies, body_chars):
    page = get(BROWSE)
    rows = []
    for m in re.finditer(r'<div class="xtr">(.*?)</div>\s*</div>', page, re.S):
        row = m.group(1)
        subj = re.search(r'subj-col[^"]*">\s*<span>(.*?)</span>', row, re.S)
        frm = re.search(r'from-col">(.*?)</div>', row, re.S)
        date = re.search(r'date-col">(.*?)</div>', row, re.S)
        link = re.search(r'url-col d-none">(.*?)</div>', row, re.S)
        if subj and date and link:
            rows.append((date.group(1).strip(), text_of(frm.group(1)) if frm else "?",
                         text_of(subj.group(1)), ARCHIVE + link.group(1).strip()))
    if not rows:
        print("## Mailing list: ERROR — no messages parsed from the browse page (layout changed?)")
        return 1
    day = since_dt.strftime("%Y-%m-%d")
    hits = [r for r in rows if r[0] >= day]
    print(f"## Mailing list: {len(hits)} message(s) dated {day} or later (dates are days, UTC)")
    for date, frm, subj, link in hits:
        print(f"  {date}  {frm}: {subj}\n    {link}")
        if bodies:
            try:
                text = message_text(link)
                print("    | " + "\n    | ".join(text[:body_chars].splitlines()) + ("\n    | …" if len(text) > body_chars else ""))
            except Exception as e:
                print(f"    ERROR reading message: {e}")
    if hits and len(hits) == len(rows):
        print(f"  NOTE: every message on the page ({len(rows)}) is in the window; older ones may be missing — "
              f"page through {BROWSE}")
    return 0


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "msg":
        if len(sys.argv) != 3:
            sys.exit("usage: ietf_activity.py msg URL")
        try:
            print(message_text(sys.argv[2]))
        except Exception as e:
            sys.exit(f"ERROR: {e}")
        return 0
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--since", required=True, help="window start, ISO 8601 UTC, e.g. 2026-12-14T12:00:00Z")
    ap.add_argument("--bodies", action="store_true", help="print each mailing-list message's text")
    ap.add_argument("--body-chars", type=int, default=4000)
    ap.add_argument("--skip", default="", help="comma-separated parts to skip: datatracker,list")
    args = ap.parse_args()
    since_dt = parse_ts(args.since).astimezone(datetime.timezone.utc)
    skip = set(args.skip.split(","))
    rc = 0
    if "datatracker" not in skip:
        try:
            datatracker(since_dt)
        except Exception as e:
            print(f"## Datatracker: ERROR — {e}")
            rc = 1
        print()
    if "list" not in skip:
        try:
            rc |= mailing_list(since_dt, args.bodies, args.body_chars)
        except Exception as e:
            print(f"## Mailing list: ERROR — {e}")
            rc = 1
    return rc


if __name__ == "__main__":
    sys.exit(main())
