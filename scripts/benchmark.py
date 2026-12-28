import asyncio
import cProfile
import pstats
import sys
import time
import tracemalloc

from baleropy import Bot, Dispatcher, F, Router
from baleropy.methods import GetUpdates
from baleropy.types import Update

raw = {
    "update_id": 1,
    "message": {
        "message_id": 1,
        "date": 1,
        "chat": {"id": 1, "type": "private"},
        "from": {"id": 1},
        "text": "hello",
    },
}
bot = Bot("1:test")
dp = Dispatcher()
r = Router()
dp.include_router(r)


@r.message(F.text, F.text == "hello")
async def handle(message, bot, state):
    return message.message_id


method = GetUpdates()


async def run(n, kind):
    samples = []
    cpu = time.process_time()
    start = time.perf_counter()
    for i in range(n):
        t = time.perf_counter()
        if kind == "route":
            assert await dp.feed_raw_update(bot, raw) == 1
        elif kind == "model":
            assert Update.model_validate(raw).update_id == 1
        else:
            assert method.build_response([raw], bot)[0].update_id == 1
        if i % max(1, n // 10000) == 0:
            samples.append(time.perf_counter() - t)
    elapsed = time.perf_counter() - start
    samples.sort()
    print(
        kind,
        n,
        round(elapsed, 5),
        round(time.process_time() - cpu, 5),
        round(n / elapsed),
        *[round(samples[len(samples) * q // 100] * 1e6, 2) for q in (50, 95, 99)],
        flush=True,
    )


async def main():
    for k in ("route", "model", "decode"):
        if len(sys.argv) > 1:
            p = cProfile.Profile()
            p.enable()
            await run(1000, k)
            p.disable()
            pstats.Stats(p).strip_dirs().sort_stats("tottime").print_stats(10)
        else:
            tracemalloc.start()
            await run(1000, k)
            print("peak", tracemalloc.get_traced_memory()[1])
            tracemalloc.stop()
            for n in (1000, 10000, 100000, 1000000):
                for _ in range(3):
                    await run(n, k)


asyncio.run(main())
