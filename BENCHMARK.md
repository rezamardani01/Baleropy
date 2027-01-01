# Benchmarking Baleropy 0.5.0 development

[All measured changes, percentiles and memory](benchmarks/results/README.md) · [Raw JSON Lines](benchmarks/results)

## Reproduction

Use an idle machine, one interpreter per process and the same dependency versions for both checkouts. On Windows PowerShell, from the library root with the development package and benchmark dependencies installed in an isolated Python 3.12 environment, run

```powershell
$env:PYTHONPATH = "."
python benchmarks/suite.py baleropy 1000 10000 100000 1000000
python benchmarks/suite.py bauson 1000 10000
python benchmarks/suite.py balethon 1000 10000
python benchmarks/components.py
python benchmarks/response.py
python benchmarks/polling.py
python benchmarks/report.py
```

For baseline runs point PYTHONPATH to an unpacked git archive of e6bf2f6ff50c5e5d512a021c17cd0f2a8e37c36b. Keep the harness from development. The CLI writes JSON Lines except report.py, which renders the archived measurements. Redirect comparable suite runs to files and run python benchmarks/compare.py base.jsonl dev.jsonl delta.json to produce Markdown and fail on any median decline larger than 15%. Keep Python assertions enabled.

## Measurement protocol

Windows, Intel Core i5-1135G7, 8 logical processors. Paired files used CPython 3.12.16, aiohttp 3.14.5, Pydantic 2.14.4, httpx 0.28.1, Bauson 1.13.6 and Balethon 1.1.0. The comparison uses the release distributions. Their metadata did not establish exact source commits. The reviewed source snapshots were [Bauson f74bc01](https://github.com/SAUMS-1391/bauson/tree/f74bc0193d1ac6707fcb89beb28fa3459911f4d9) and [Balethon 1a1834f](https://github.com/Balethon/Balethon/tree/1a1834f37787d96781431297436447bd0c0f2853). Bauson source identifies as 1.13.0 with a different package layout. Balethon source identifies as 2.0.0. Both use permissive licenses. The comparison adapters use installed code and invoke internal entry points that may change.

Development kept the 0.4.0 package version. The 3.15 scale sweep used the hot path at 427c005. The paired 3.12 checks used 47bf1bb, polling used the change in 7227ac8 and the extended response check used 7e9fd74. Files prefixed py312 are earlier exploratory runs. The unprefixed baleropy, dev and bauson runs used CPython 3.15.2, with other local tasks sometimes running concurrently. Balethon 1.1.0 raised IndexError in Object.validate_types on 3.15. The separate headbt run used source 2.0.0. Missing runs are not scored as zero.

- A fresh dictionary contains one private text message. Each suite case warms up for 200 operations before five repetitions per size. Median operations/s count input construction. Every hundredth operation contributes a latency sample in microseconds. CPU is process time / elapsed time, noisy on short samples. Startup includes module import, construction and registration in a fresh process. Bauson loads submodules after the top-level import.
- Dispatch waits for handler completion and checks text and count. Baleropy uses feed_raw_update with default FSM. Bauson performs a queue put/get for its task_done contract and calls _process_update. Balethon wraps, binds and propagates through the chain. Worker scheduling, real networking and delivery guarantees are outside this comparison.
- Parse measures each default wrapper. Bauson exposes dynamic data, Baleropy eagerly validates nested models and preserves unknown fields, Balethon inspects annotations. Different validation guarantees limit direct interpretation. The construct case trusts an existing message. Only validate and json exercise Baleropy validation of untrusted data.
- Peak RSS covers the whole worker including imports and tracing. Separate tracemalloc peaks retain 1,000 parsed objects or process 1,000 dispatches. Retained model peak fell from 4,246,216 to 3,511,072 bytes (17.3%). Worker peak fell from 56,451,072 to 55,140,352 bytes (2.3%). Traced live bytes after collection at 5k, 10k and 15k were 256, 368 and 801 for both. This limited probe cannot exclude long-term leaks.
- Components use a nested router with the matching handler last, a forwarding middleware chain, a 32-update batch and a mocked GetMe envelope. Polling uses 5,000 parsed updates per run. Under 3.12 dispatch changed by -7.4% at 10k and +23.4% at 100k. At 100k on 3.15 it changed by -13.2%. The million-update run varied widely. Short response samples showed -35.4%, longer runs +5.1%. Serialization remained about 3% slower in the longer check. Treat these as machine-specific observations. No consistent speedup, production latency or overall ranking is established.

## Interpretation

Bauson led local throughput. Its dynamic wrappers and short sequential handler path do less work per message. Balethon had the lowest paired peak RSS and exposes chain dispatch and an HTTPX transport. Baleropy uses aiohttp and Pydantic, aliases, DI, router nesting, keyed FSM isolation and explicit transport errors. Direct runtime dependency counts were three for Bauson, one for Balethon and two for Baleropy. Their offline speed does not establish security or reliability under load.

The requested 2–5× construction target and 20–40% memory reduction remain unverified. Next steps are repeated interleaved runs on a dedicated host, a longer Redis-backed soak, full-scale competitor runs and a separately authorized test-bot network workload. No credentials or live messages were used.
