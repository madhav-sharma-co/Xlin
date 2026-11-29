#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Axion Co.
# SPDX-License-Identifier: GPL-3.0-or-later
"""Median of each XLIN-BENCH metric per variant. Logs are named <variant>-<round>.log. Informational:
a shared CI runner is noisy; the numbers show which setting matters, they are not a performance claim."""
import glob, os, re, statistics, sys

d = sys.argv[1]
base = sys.argv[2] if len(sys.argv) > 2 else "baseline"
data, info = {}, {}
for f in sorted(glob.glob(os.path.join(d, "*.log"))):
    v = re.sub(r"-\d+\.log$", "", os.path.basename(f))
    for l in open(f, errors="replace"):
        m = re.match(r"XLIN-BENCH: (\S+) ([\d.]+) (\S+)", l)
        if m:
            data.setdefault(m.group(1), {}).setdefault(v, []).append(float(m.group(2)))
        m = re.match(r"XLIN-PERF: (cmdline|thp) (.*)", l)
        if m:
            info.setdefault(v, {})[m.group(1)] = m.group(2).strip()
variants = list(dict.fromkeys(re.sub(r"-\d+\.log$", "", os.path.basename(f)) for f in sorted(glob.glob(os.path.join(d, "*.log")))))
if not data:
    print("**No benchmark output was found.**")
    sys.exit(1)
print("### Page-fault investigation (medians; informational, shared runner)\n")
print("| variant | THP at boot (guest) | command line |\n|---|---|---|")
for v in variants:
    print(f"| {v} | {info.get(v, {}).get('thp', '?')} | `{info.get(v, {}).get('cmdline', '?')}` |")
for metric in ("page-fault", "munmap-64MiB", "fork-exit-wait"):
    if metric not in data:
        continue
    print(f"\n**{metric}**\n\n| variant | median | vs {base} | samples |\n|---|---|---|---|")
    b = statistics.median(data[metric][base]) if data[metric].get(base) else None
    for v in variants:
        xs = data[metric].get(v, [])
        if not xs:
            print(f"| {v} | - | - | 0 |")
            continue
        m = statistics.median(xs)
        rel = f"{m / b:.2f}x" if b else "-"
        print(f"| {v} | {m:.2f} | {rel} | {len(xs)} |")
