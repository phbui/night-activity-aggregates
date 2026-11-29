"""Checks the release: row counts match release_counts.json, every row and outline feature
carries the licence tag of its folder, and every record folder has its licence and notice.
Standard library only. Run from the repository root: python scripts/check_release.py"""
import csv, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REC = {"A": "record-A-cc-by-4.0", "B": "record-B-odbl-1.0", "C": "record-C-cc-by-sa-4.0", "D": "record-D-cc-by-nc-4.0"}
counts = json.load(open(os.path.join(ROOT, "release_counts.json")))
bad = []
for k, d in REC.items():
    p = os.path.join(ROOT, d)
    for need in ("LICENSE.txt", "NOTICE.md"):
        if not os.path.isfile(os.path.join(p, need)): bad.append(f"{d}: missing {need}")
    for name, want in counts[k].items():
        if not name.endswith(".csv"): continue
        f = os.path.join(p, name)
        if want == 0:
            if os.path.exists(f): bad.append(f"{d}/{name}: present, expected absent")
            continue
        n = 0
        with open(f, newline="", encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                n += 1
                if row["licence_record"] != k: bad.append(f"{d}/{name}: row tagged {row['licence_record']}"); break
        if n != want: bad.append(f"{d}/{name}: {n} rows, expected {want}")
    files = feats = 0
    u = os.path.join(p, "units")
    for fn in sorted(os.listdir(u)) if os.path.isdir(u) else []:
        fs = json.load(open(os.path.join(u, fn), encoding="utf-8"))["features"]
        files += 1; feats += len(fs)
        if any(ft["properties"]["licence_record"] != k for ft in fs): bad.append(f"{d}/units/{fn}: feature with another licence tag")
    if files != counts[k]["outline_files"] or feats != counts[k]["outline_features"]:
        bad.append(f"{d}/units: {files} files and {feats} features, expected {counts[k]['outline_files']} and {counts[k]['outline_features']}")
print("PASS" if not bad else "FAIL")
for b in bad: print("  ", b)
sys.exit(1 if bad else 0)
