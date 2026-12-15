#!/usr/bin/env python3
"""Interop runner results: list nightly runs, summarize one, or compare two.

    python3 -I tools/interop.py runs [-n 7]
    python3 -I tools/interop.py show [RUN]
    python3 -I tools/interop.py diff [OLD NEW]

RUN is a result directory name such as 2026-12-15_001828, or a path to a local
summary.json. `show` defaults to the newest run; `diff` defaults to the two
newest. Summaries are cached in --cache (default: $TMPDIR/moq-interop-cache).

The headline matches the wiki's format: pass/fail/skip/timeout of N cells and
the pass rate, clients × relays, and the draft classification counts
(at/ahead/behind target). `diff` lists every cell (client, relay, mode) whose
status changed, and the pass counts of the remote relays. Needs `gh` for
listing runs; summaries are fetched from GitHub Pages with `curl`, falling
back to `gh`.
"""
import argparse
import collections
import json
import os
import re
import subprocess
import sys
import tempfile

REPO = "englishm/moq-interop-runner"
PAGES = "https://englishm.github.io/moq-interop-runner/results"
RUN_RE = re.compile(r"^\d{4}-\d{2}-\d{2}_\d{6}$")
STATUSES = ["pass", "fail", "skip", "timeout"]


def list_runs():
    r = subprocess.run(["gh", "api", f"repos/{REPO}/contents/results?ref=gh-pages", "--jq", ".[].name"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"listing runs failed: {r.stderr.strip()}")
    return sorted(n for n in r.stdout.split() if RUN_RE.match(n))


def load(run, cache):
    if os.path.isfile(run):
        return os.path.basename(run), json.load(open(run))
    os.makedirs(cache, exist_ok=True)
    path = os.path.join(cache, f"{run}.summary.json")
    if not os.path.exists(path):
        r = subprocess.run(["curl", "-fsSL", "--max-time", "60", "-A", "moq-llm-wiki-tools",
                            f"{PAGES}/{run}/summary.json"], capture_output=True)
        data = r.stdout
        if r.returncode != 0:
            r = subprocess.run(["gh", "api", f"repos/{REPO}/contents/results/{run}/summary.json?ref=gh-pages",
                                "-H", "Accept: application/vnd.github.raw"], capture_output=True)
            if r.returncode != 0:
                sys.exit(f"fetching {run} failed: {r.stderr.decode().strip()}")
            data = r.stdout
        json.loads(data)  # refuse to cache anything that is not JSON
        with open(path, "wb") as f:
            f.write(data)
    return run, json.load(open(path))


def cells(d):
    return {(r["client"], r["relay"], r["mode"]): r for r in d["runs"]}


def remote_relays(d):
    out = collections.defaultdict(lambda: [0, 0])
    for r in d["runs"]:
        if r["mode"].startswith("remote"):
            out[r["relay"]][1] += 1
            out[r["relay"]][0] += r["status"] == "pass"
    return out


def headline(name, d):
    runs = d["runs"]
    n = len(runs)
    c = collections.Counter(r["status"] for r in runs)
    cl = collections.Counter(r.get("classification") for r in runs)
    extra = {k: v for k, v in c.items() if k not in STATUSES}
    counts = "/".join(str(c[s]) for s in STATUSES)
    lines = [
        f"{name}  (timestamp {d.get('timestamp')}, target {d.get('target_version')})",
        f"  {counts} of {n} (pass/fail/skip/timeout) = {100 * c['pass'] / n:.1f}% pass"
        + (f"; other statuses {dict(extra)}" if extra else ""),
        f"  {len({r['client'] for r in runs})} clients × {len({r['relay'] for r in runs})} relays; "
        f"at {cl.get('at', 0)} · ahead {cl.get('ahead', 0)} · behind {cl.get('behind', 0)}",
    ]
    rr = remote_relays(d)
    if rr:
        parts = [f"{k} {p}/{t}" for k, (p, t) in sorted(rr.items(), key=lambda x: (-x[1][0], x[0]))]
        lines.append("  remote relays (pass/cells): " + ", ".join(parts))
    if RUN_RE.match(name):
        lines.append(f"  report: {PAGES}/{name}/report.html")
    return "\n".join(lines)


def cmd_runs(args):
    for name in list_runs()[-args.n:]:
        print(f"{name}  {PAGES}/{name}/report.html")


def cmd_show(args):
    run = args.run or list_runs()[-1]
    print(headline(*load(run, args.cache)))


def cmd_diff(args):
    if args.old and args.new:
        old, new = args.old, args.new
    elif args.old or args.new:
        sys.exit("give both OLD and NEW, or neither")
    else:
        old, new = list_runs()[-2:]
    (na, a), (nb, b) = load(old, args.cache), load(new, args.cache)
    print(headline(na, a))
    print(headline(nb, b))
    pa = sum(r["status"] == "pass" for r in a["runs"])
    pb = sum(r["status"] == "pass" for r in b["runs"])
    ra, rb = 100 * pa / len(a["runs"]), 100 * pb / len(b["runs"])
    print(f"\npass {pa} → {pb} ({pb - pa:+d}); {ra:.1f}% → {rb:.1f}% ({rb - ra:+.1f} pt)")

    ca, cb = cells(a), cells(b)
    flips = collections.defaultdict(list)
    for k in sorted(set(ca) & set(cb)):
        sa, sb = ca[k]["status"], cb[k]["status"]
        if sa != sb:
            flips[(sa, sb)].append(k)
    total = sum(len(v) for v in flips.values())
    up = sum(len(v) for (sa, sb), v in flips.items() if sb == "pass")
    down = sum(len(v) for (sa, sb), v in flips.items() if sa == "pass")
    print(f"changed cells: {total} ({up} to pass, {down} from pass)")
    for (sa, sb), ks in sorted(flips.items(), key=lambda x: (x[0][1] != "pass", x[0])):
        print(f"  {sa} → {sb} ({len(ks)}):")
        for k in ks:
            ver = cb[k].get("version", "?")
            print(f"    {k[0]} → {k[1]} [{k[2]}] ({ver})")
    added, removed = sorted(set(cb) - set(ca)), sorted(set(ca) - set(cb))
    if added:
        print(f"cells added ({len(added)}): " + "; ".join(f"{c} → {r} [{m}] {cb[(c, r, m)]['status']}" for c, r, m in added))
    if removed:
        print(f"cells removed ({len(removed)}): " + "; ".join(f"{c} → {r} [{m}]" for c, r, m in removed))

    xa, xb = remote_relays(a), remote_relays(b)
    changed = [k for k in sorted(set(xa) | set(xb)) if xa.get(k, [0, 0]) != xb.get(k, [0, 0])]
    if changed:
        print("remote relays changed (pass/cells): " + ", ".join(
            f"{k} {xa.get(k, [0, 0])[0]}/{xa.get(k, [0, 0])[1]} → {xb.get(k, [0, 0])[0]}/{xb.get(k, [0, 0])[1]}" for k in changed))
    dark = [k for k, (p, t) in sorted(xb.items()) if p == 0]
    print("remote relays with no pass: " + (", ".join(dark) if dark else "none"))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--cache", default=os.path.join(tempfile.gettempdir(), "moq-interop-cache"))
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("runs", help="list the newest runs")
    p.add_argument("-n", type=int, default=7)
    p.set_defaults(func=cmd_runs)
    p = sub.add_parser("show", help="summarize one run (default: newest)")
    p.add_argument("run", nargs="?")
    p.set_defaults(func=cmd_show)
    p = sub.add_parser("diff", help="compare two runs (default: the two newest)")
    p.add_argument("old", nargs="?")
    p.add_argument("new", nargs="?")
    p.set_defaults(func=cmd_diff)
    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
