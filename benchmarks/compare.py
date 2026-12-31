"""Compare two JSONL runs from the same runner and emit JSON and Markdown."""

import json
import sys
from pathlib import Path


def read(path):
    rows = [json.loads(line) for line in Path(path).read_text().splitlines()]
    return {(row["case"], row["n"]): row["median"] for row in rows if "median" in row}


if __name__ == "__main__":
    before, after = map(read, sys.argv[1:3])
    if not before or before.keys() != after.keys():
        raise SystemExit("Missing or unmatched cases")
    print("| Case | N | Base ops/s | Candidate ops/s | Change |")
    print("|---|---:|---:|---:|---:|")
    results = []
    for key, base in before.items():
        case, n = key
        change = after[key] / base - 1
        results.append(dict(case=case, n=n, base=base, candidate=after[key], change=change))
        print(f"| {case} | {n} | {base:,.0f} | {after[key]:,.0f} | {change:+.1%} |")
    Path(sys.argv[3]).write_text(json.dumps(results, indent=2))
    if any(row["change"] < -0.15 for row in results):
        raise SystemExit("Over 15% slower. Reproduce on an idle runner before merging.")
