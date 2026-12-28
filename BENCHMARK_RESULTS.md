# Offline benchmark results

Windows 10 build 19045, Core i5-1135G7, 8 logical processors. CPython 3.15.2, Pydantic 2.14.4, aiohttp 3.14.5. Run python -m scripts.benchmark from a checkout with these dependencies. To repeat the baseline, run the same script with PYTHONPATH pointing at bee5ef0. Leave Python assertions enabled. Use the profile argument for cProfile.

Three runs per size after a separate 1,000-operation tracemalloc run. Each row gives medians, with min–max for throughput. CPU is process time. Means use total wall time. Percentiles sample up to 10,000 evenly spaced operations per run. These figures include harness overhead. No network, external storage or actual payments. The machine was shared with other work and clock speed was uncontrolled. The release candidate ran before the final metadata, polling and validation edits. Small differences are inconclusive.

- route · Raw private text dictionary, validated Update, built-in user and FSM middleware, nested router, two magic filters and an async handler with bot and state injection.
- model · Update.model_validate on the same input.
- decode · GetUpdates.build_response validating a one-item list with bot binding. Excludes HTTP and JSON parsing.

|Path|N|Build|Updates/s (range)|Wall s|CPU s|Mean µs|p50 µs|p95 µs|p99 µs|
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
|route|1,000|0.3.6|25,983 (25,012–26,532)|0.03849|0.0469|38.49|36.80|43.10|65.70|
|route|1,000|0.4.0|28,467 (28,307–28,602)|0.03513|0.0312|35.13|34.60|38.00|39.50|
|route|10,000|0.3.6|24,097 (23,392–24,690)|0.41499|0.4219|41.50|40.00|61.10|78.10|
|route|10,000|0.4.0|27,423 (27,150–27,953)|0.36465|0.3750|36.47|34.90|40.60|58.70|
|route|100,000|0.3.6|22,959 (22,724–23,112)|4.35564|4.2500|43.56|38.60|69.80|100.10|
|route|100,000|0.4.0|21,755 (16,982–26,641)|4.59664|4.5312|45.97|38.80|91.00|148.20|
|route|1,000,000|0.3.6|17,550 (17,079–17,697)|56.98063|56.2812|56.98|45.70|106.10|171.30|
|route|1,000,000|0.4.0|23,378 (22,813–25,636)|42.77497|42.1094|42.77|37.90|73.40|116.90|
|model|1,000|0.3.6|69,891 (69,091–71,111)|0.01431|0.0000|14.31|13.90|14.90|21.20|
|model|1,000|0.4.0|45,422 (40,902–56,037)|0.02202|0.0312|22.02|21.10|36.60|66.00|
|model|10,000|0.3.6|61,540 (59,322–71,048)|0.16250|0.1719|16.25|13.90|30.70|33.10|
|model|10,000|0.4.0|44,658 (40,779–45,837)|0.22392|0.2031|22.39|21.00|39.50|68.40|
|model|100,000|0.3.6|43,277 (39,969–60,955)|2.31069|2.2344|23.11|20.00|42.30|67.10|
|model|100,000|0.4.0|39,102 (33,841–42,030)|2.55742|2.4688|25.57|21.80|59.40|68.10|
|model|1,000,000|0.3.6|55,015 (54,482–60,276)|18.17693|17.7969|18.18|13.90|33.70|56.90|
|model|1,000,000|0.4.0|61,118 (46,435–63,389)|16.36174|16.0312|16.36|14.20|32.10|46.40|
|decode|1,000|0.3.6|4,040 (3,984–5,010)|0.24755|0.2344|247.55|196.20|579.60|694.80|
|decode|1,000|0.4.0|65,099 (61,913–65,156)|0.01536|0.0156|15.36|15.10|15.50|18.40|
|decode|10,000|0.3.6|5,785 (5,349–8,300)|1.72858|1.5000|172.86|132.20|307.50|533.60|
|decode|10,000|0.4.0|63,477 (49,117–64,889)|0.15754|0.1562|15.75|15.00|26.80|32.90|
|decode|100,000|0.3.6|6,228 (4,627–8,084)|16.05750|15.8906|160.58|133.70|303.40|553.50|
|decode|100,000|0.4.0|46,955 (46,114–47,255)|2.12972|2.0938|21.30|15.40|37.10|63.20|
|decode|1,000,000|0.3.6|6,069 (6,005–6,095)|164.76552|161.9219|164.77|132.50|320.70|556.30|
|decode|1,000,000|0.4.0|48,569 (47,413–54,781)|20.58933|20.0469|20.59|15.20|37.00|63.20|

## Million-update throughput and traced allocations

- route · 1.33× baseline (+33.2%). Peak Python allocations in warm-up 58,016 → 56,808 bytes.
- model · 1.11× baseline (+11.1%). Peak Python allocations in warm-up 34,864 → 34,864 bytes.
- decode · 8.00× baseline (+700.3%). Peak Python allocations in warm-up 39,540 → 36,732 bytes.

These peaks measure Python allocations during a short traced run. They exclude native buffers and do not establish peak RSS or a sustained reduction in memory. All measured operations returned the expected ID. Repeated identical IDs do not measure transport loss.

## Mixed traffic

Run python -m scripts.mixed_benchmark for 10,000 alternating messages and callbacks, 64 identities, three additional middleware layers, injected state and a memory FSM write per event. Every returned ID was checked. Three runs per width in updates/s.

- before · single import 0.5864 s. Width 1 median 19,605 (16,632–21,976). Width 32 median 19,024 (18,849–19,286).
- after · single import 0.6848 s. Width 1 median 21,148 (18,558–22,516). Width 32 median 19,288 (17,544–21,317).

## Bauson reference

[Source revision](https://github.com/SAUMS-1391/bauson/tree/a9499d8874659208f7ccdcf7a45113bf3850d9c8). The same text dictionary and timing loop were used with models.Update(raw, None) from the standalone module. Bauson constructs a dynamic object with different validation semantics. This is a constructor reference only. No equivalent end-to-end dispatcher comparison or ranking is implied.

|Path|N|Build|Updates/s (range)|Wall s|CPU s|Mean µs|p50 µs|p95 µs|p99 µs|
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
|model|1,000|Bauson|273,157 (267,824–278,839)|0.00366|0.0000|3.66|3.50|3.70|5.20|
|model|10,000|Bauson|274,109 (192,736–290,226)|0.03648|0.0312|3.65|3.50|3.70|6.20|
|model|100,000|Bauson|267,617 (250,414–271,150)|0.37367|0.3750|3.74|3.40|6.60|7.30|
|model|1,000,000|Bauson|248,085 (220,204–252,717)|4.03087|3.9062|4.03|3.50|7.10|7.90|
