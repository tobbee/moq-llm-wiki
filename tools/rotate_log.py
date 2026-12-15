#!/usr/bin/env python3
"""Keep wiki/log.md to the current month; move older entries to monthly archives.

    python3 -I tools/rotate_log.py [--dry-run]

The current month is the month of the newest (topmost) entry in log.md, so run
this after writing a new entry: on the first entry of a new month it moves the
previous month to wiki/log-YYYY-MM.md. Otherwise it changes nothing except the
"Earlier months" line under the log's intro, which it rebuilds from the archive
files present.

An entry starts at a line "# YYYY-MM-DD ..." and runs to the next one. Archives
keep entries newest first; moving into an existing archive puts the moved
entries on top and skips any whose heading the archive already has.
"""
import argparse
import datetime
import os
import re
import sys

WIKI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "wiki")
ENTRY = re.compile(r"^# (\d{4})-(\d{2})-\d{2}\b", re.M)
NAV = "**Earlier months**:"
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]


def month_name(ym):
    y, m = ym.split("-")
    return f"{MONTHS[int(m) - 1]} {y}"


def split_frontmatter(text):
    if not text.startswith("---\n"):
        return "", text
    end = text.index("\n---\n", 4) + len("\n---\n")
    return text[:end], text[end:]


def split_entries(body):
    """Return (preamble, [(ym, heading, text), ...]) in file order."""
    starts = [m.start() for m in ENTRY.finditer(body)]
    if not starts:
        return body, []
    entries = []
    for i, s in enumerate(starts):
        e = starts[i + 1] if i + 1 < len(starts) else len(body)
        chunk = body[s:e].rstrip("\n") + "\n\n"
        m = ENTRY.match(chunk)
        entries.append((f"{m.group(1)}-{m.group(2)}", chunk.split("\n", 1)[0], chunk))
    return body[:starts[0]], entries


def set_last_updated(fm, today):
    return re.sub(r"^last_updated: .*$", f"last_updated: {today}", fm, count=1, flags=re.M)


def archive_names(wiki):
    names = [f[4:11] for f in os.listdir(wiki) if re.fullmatch(r"log-\d{4}-\d{2}\.md", f)]
    return sorted(names, reverse=True)


def nav_line(yms):
    if not yms:
        return ""
    return NAV + " " + " · ".join(f"[[log-{ym}|{month_name(ym)}]]" for ym in yms)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--dry-run", action="store_true", help="report what would move, write nothing")
    ap.add_argument("--wiki", default=WIKI, help="wiki directory (default: the repo's wiki/)")
    args = ap.parse_args()
    wiki = os.path.abspath(args.wiki)
    today = datetime.date.today().isoformat()

    log_path = os.path.join(wiki, "log.md")
    fm, body = split_frontmatter(open(log_path, encoding="utf-8").read())
    preamble, entries = split_entries(body)
    if not entries:
        print("log.md has no entries; nothing to do")
        return 0

    current = entries[0][0]
    yms_in_order = [ym for ym, _, _ in entries]
    if yms_in_order != sorted(yms_in_order, reverse=True):
        print("warning: log.md entries are not in newest-first month order", file=sys.stderr)

    keep = [e for e in entries if e[0] == current]
    move = {}
    for ym, heading, text in entries:
        if ym != current:
            move.setdefault(ym, []).append((heading, text))

    for ym, items in sorted(move.items(), reverse=True):
        path = os.path.join(wiki, f"log-{ym}.md")
        if os.path.exists(path):
            afm, abody = split_frontmatter(open(path, encoding="utf-8").read())
            apre, aentries = split_entries(abody)
            have = {h for _, h, _ in aentries}
            new = [(h, t) for h, t in items if h not in have]
            texts = [t for _, t in new] + [t for _, _, t in aentries]
            afm = set_last_updated(afm, today)
        else:
            new = items
            texts = [t for _, t in items]
            afm = (f"---\ntitle: Wiki Log — {month_name(ym)}\ntags: [log, maintenance, archive]\n"
                   f"date: {today}\nlast_updated: {today}\nstatus: archived\n---\n")
            apre = (f"\nLog entries for {month_name(ym)}, newest first. "
                    f"The current month and the list of all months are in [[log]].\n\n")
        print(f"{'would move' if args.dry_run else 'moved'} {len(new)} entr{'y' if len(new) == 1 else 'ies'} "
              f"to log-{ym}.md ({len(items) - len(new)} already there)")
        if not args.dry_run:
            with open(path, "w", encoding="utf-8") as f:
                f.write(afm + apre + "".join(texts).rstrip("\n") + "\n")

    # Rebuild the "Earlier months" line from the archives that now exist.
    yms = archive_names(wiki)
    if args.dry_run:
        yms = sorted(set(yms) | set(move), reverse=True)
    pre_lines = [l for l in preamble.rstrip("\n").split("\n") if not l.startswith(NAV)]
    while pre_lines and pre_lines[-1] == "":
        pre_lines.pop()
    new_pre = "\n".join(pre_lines) + "\n\n" + (nav_line(yms) + "\n\n" if yms else "")
    new_text = (set_last_updated(fm, today) if move else fm) + new_pre + "".join(t for _, _, t in keep).rstrip("\n") + "\n"
    old_text = fm + body
    if new_text != old_text and not args.dry_run:
        with open(log_path, "w", encoding="utf-8") as f:
            f.write(new_text)
    print(f"log.md keeps {len(keep)} entr{'y' if len(keep) == 1 else 'ies'} for {month_name(current)}"
          + ("" if move else "; nothing to move"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
