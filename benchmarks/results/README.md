# Offline benchmark tables

## Python 3.12.16 on Windows, 10,000 fresh text updates per run

| Package | Parse/s | Dispatch/s | P50/P95/P99 µs | Peak RSS MiB | Import/start ms |
|---|---:|---:|---:|---:|---:|
| Baleropy 0.4.0 | 78,046 | 35,762 | 27.7/34.4/71.2 | 53.8 | 833.3/833.5 |
| Baleropy dev | 74,349 | 33,107 | 28.9/32.9/83.8 | 52.6 | 554.9/555.1 |
| Bauson 1.13.6 | 241,042 | 157,852 | 6.3/7.1/12.9 | 38.7 | 9.2/258.3 |
| Balethon 1.1.0 | 2,095 | 1,647 | 461.4/993.4/1760.8 | 35.1 | 386.8/387.2 |

## Python 3.12 short runs

| Case | Base/s | Dev/s | Change |
|---|---:|---:|---:|
| parse 1000 | 78,341 | 72,784 | -7.1% |
| parse 10000 | 78,046 | 74,349 | -4.7% |
| dispatch 1000 | 32,668 | 34,090 | +4.4% |
| dispatch 10000 | 35,762 | 33,107 | -7.4% |


## Python 3.12 longer check

| Case | Base/s | Dev/s | Change |
|---|---:|---:|---:|
| parse 100000 | 87,158 | 151,608 | +73.9% |
| dispatch 100000 | 22,848 | 28,198 | +23.4% |


## Python 3.12 longer response check

| Case | Base/s | Dev/s | Change |
|---|---:|---:|---:|
| response 100000 | 155,009 | 162,893 | +5.1% |
| dump 100000 | 272,899 | 264,994 | -2.9% |


## Python 3.12 components

| Case | Base/s | Dev/s | Change |
|---|---:|---:|---:|
| construct 1000 | 254,162 | 344,246 | +35.4% |
| validate 1000 | 100,428 | 160,862 | +60.2% |
| json 1000 | 100,816 | 167,777 | +66.4% |
| dump 1000 | 292,244 | 277,308 | -5.1% |
| response 1000 | 176,744 | 114,193 | -35.4% |
| fsm 1000 | 188,736 | 305,605 | +61.9% |
| handlers-1 10000 | 79,069 | 79,647 | +0.7% |
| handlers-10 1000 | 27,186 | 28,663 | +5.4% |
| handlers-100 100 | 3,802 | 4,415 | +16.1% |
| handlers-1000 20 | 380 | 390 | +2.8% |
| middleware-1 10000 | 77,586 | 83,899 | +8.1% |
| middleware-10 1000 | 57,422 | 62,644 | +9.1% |
| middleware-100 100 | 20,927 | 20,439 | -2.3% |
| middleware-1000 20 | recursion | 859 | — |
| batch32 100 | 981 | 1,120 | +14.1% |


## Python 3.12 mocked polling, by admission limit

| Case | Base/s | Dev/s | Change |
|---|---:|---:|---:|
| poll 4 | 44,487 | 50,075 | +12.6% |
| poll 50 | 35,305 | 42,283 | +19.8% |


## Python 3.15.2 exploratory scale sweep

| Case | Base/s | Dev/s | Change |
|---|---:|---:|---:|
| parse 1000 | 75,964 | 124,106 | +63.4% |
| parse 10000 | 73,530 | 118,060 | +60.6% |
| parse 100000 | 73,109 | 110,735 | +51.5% |
| parse 1000000 | 76,953 | 110,244 | +43.3% |
| dispatch 1000 | 33,612 | 42,423 | +26.2% |
| dispatch 10000 | 33,313 | 41,629 | +25.0% |
| dispatch 100000 | 32,316 | 28,034 | -13.2% |
| dispatch 1000000 | 19,161 | 30,166 | +57.4% |

See [methodology and limitations](../../BENCHMARK.md) before interpreting differences.
