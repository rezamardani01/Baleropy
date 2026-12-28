# Performance and reliability review · 0.4.0

## Findings

In a 1,000-response cProfile run against bee5ef0, decode took 237 ms including 175 ms in TypeAdapter core setup. Rebuilding the list schema dominated the single-update response. A bounded cache of 128 adapters reuses validation machinery. Each validation still receives the current bot through context. No response payload or Bot object is a cache key. The fast path remains subject to Pydantic validation.

Raw dispatch took 103 ms under the profiler for 1,000 updates. Nested model validation consumed 38 ms cumulatively. Callable dispatch and private attribute setup also appeared among the leading costs. The router now skips observers with no filters and no handlers, preserves outer middleware and child traversal, and bypasses empty middleware wrappers. Callable signatures were already inspected at registration. Direct calls avoid allocating partials. Unbound models retain their default private bot field without assigning it again.

## Operational limits

- Polling now waits for capacity before allocating update tasks. This bounds concurrent update tasks across bots, with a fetched page per bot still resident. Offsets track the maximum ID while preserving out-of-order items within each batch. There is no durable exactly-once guarantee.
- Webhooks reject excess background work with 503. Persist important events before acknowledgement when durable delivery is required. Redis uses optimistic transactions with up to eight attempts. Memory state is process-local. Cleared records are evicted.
- Path downloads use a temporary sibling file and replace the target after complete transfer. In-memory downloads still scale with file size. Network throughput and remote rate limits were excluded from CPU tests.
- No extra runtime dependencies. Python 3.10 remains the floor due to runtime union expressions, slotted dataclasses and strict zip. Python 3.9 support would require compatibility changes and a separate test matrix.
- Local tests used Python 3.15.2, simulated HTTP and fakeredis. No live Bale calls or real transfers were required. pip-audit reported no known issues for the isolated test dependency directory. This does not cover every supported version.

## Reproduction and limits

See [benchmark results](BENCHMARK_RESULTS.md) for all sizes and the isolated Bauson constructor comparison. The million-operation measurements were collected before the final unbound model and empty middleware fast paths. Short interleaved checks used the final implementation with the same workload in A/B/B/A/A/B order. The strongest repeatable improvement is response decoding. Routing rates varied enough that a fixed speedup should not be assumed. There is no claim of lower total process RAM, faster network service, equivalent Bauson validation or a full million-event matrix for every filter and middleware combination.

|Final check|N|Baseline median (range), updates/s|Release median (range), updates/s|
|---|---:|---:|---:|
|route|10,000|26,157 (23,758–26,205)|25,363 (18,903–28,297)|
|model|10,000|83,522 (80,126–84,063)|84,259 (80,242–92,809)|
|decode|10,000|8,192 (7,758–8,705)|71,724 (70,829–73,150)|
|route|100,000|22,926 (22,753–23,586)|20,967 (15,644–26,249)|

The two shorter route checks had lower medians than baseline. Their ranges overlap and the direction differs from the longer run. Treat this as a possible regression under load.

To reduce long-term machine load bias, scripts/paired_benchmark.py loads two source trees in one interpreter and alternates the order for each pair of 5,000-event batches. After two warm-up pairs the 20 measured pairs gave median throughput of 25,128 (16,658–26,863) versus 27,761 (14,760–28,872). Median paired ratio was 1.084×. Run with the baseline and current checkout directories as arguments.
