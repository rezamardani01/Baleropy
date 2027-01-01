"""Build the checked-in performance tables from unrounded run samples."""

import json
from pathlib import Path

ROOT = Path(__file__).parent / "results"


def read(stem):
    return [json.loads(line) for line in (ROOT / f"{stem}.jsonl").read_text().splitlines()]


def comparison(old, new):
    print("| Case | Base/s | Dev/s | Change |")
    print("|---|---:|---:|---:|")
    for a, b in zip(read(old), read(new), strict=True):
        if "median" not in b:
            continue
        assert (a.get("case"), a.get("n", b.get("n")), a.get("width")) == (
            b.get("case"),
            b.get("n"),
            b.get("width"),
        )
        name = b.get("case", "poll") + " " + str(b.get("n", b.get("width")))
        if "median" not in a:
            print(f"| {name} | {a['error']} | {b['median']:,.0f} | — |")
            continue
        x, y = a["median"], b["median"]
        print(f"| {name} | {x:,.0f} | {y:,.0f} | {y / x - 1:+.1%} |")
    print()


def main():
    print("""# Offline benchmark tables

## Python 3.12.16 on Windows, 10,000 fresh text updates per run

| Package | Parse/s | Dispatch/s | P50/P95/P99 µs | Peak RSS MiB | Import/start ms |
|---|---:|---:|---:|---:|---:|""")
    for stem, title in [
        ("base", "Baleropy 0.4.0"),
        ("dev", "Baleropy dev"),
        ("bauson", "Bauson 1.13.6"),
        ("balethon", "Balethon 1.1.0"),
    ]:
        rows = read("paired-" + stem)
        info, parse, dispatch = rows[0], rows[2], rows[5]
        assert dispatch["case"] == "dispatch" and dispatch["n"] == parse["n"] == 10000
        p = "/".join(f"{n:.1f}" for n in dispatch["percentiles"])
        print(
            f"| {title} | {parse['median']:,.0f} | {dispatch['median']:,.0f} | {p} | "
            f"{rows[-1]['peak_rss_bytes'] / 2**20:.1f} | "
            f"{info['imports'] * 1000:.1f}/{info['startup'] * 1000:.1f} |"
        )
    for title, old, new in [
        ("Python 3.12 short runs", "paired-base", "paired-dev"),
        ("Python 3.12 longer check", "paired-check-base", "paired-check-dev"),
        ("Python 3.12 longer response check", "response-base", "response-dev"),
        ("Python 3.12 components", "paired-components-base", "paired-components-dev"),
        ("Python 3.12 mocked polling, by admission limit", "poll-base", "poll-dev"),
        ("Python 3.15.2 exploratory scale sweep", "baleropy", "dev"),
    ]:
        print(f"\n## {title}\n")
        comparison(old, new)
    print("See [methodology and limitations](../../BENCHMARK.md) before interpreting differences.")


if __name__ == "__main__":
    main()
