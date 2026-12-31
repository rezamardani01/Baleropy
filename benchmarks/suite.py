import asyncio
import importlib
import json
import platform
import statistics
import sys
import time
import tracemalloc
from time import perf_counter as clock


def packet(i):
    return {
        "update_id": i,
        "message": {
            "message_id": i,
            "chat": {"id": 42, "type": "private"},
            "from": {"id": 42, "first_name": "Test", "is_bot": False},
            "date": 1700000000,
            "text": "hello",
        },
    }


async def main():
    name = sys.argv[1]
    start = clock()
    lib = importlib.import_module(name)
    imported = clock()
    hits = 0

    async def handle(event):
        nonlocal hits
        assert event.text == "hello"
        hits += 1

    if name == "baleropy":
        from baleropy.types import Update

        bot = lib.Bot("1:test")
        dp = lib.Dispatcher()
        dp.message()(handle)
        parse = Update.model_validate

        async def send(raw):
            await dp.feed_raw_update(bot, raw)
    elif name == "bauson":
        from bauson.bale.bot import BotClient
        from bauson.bale.models import Update as BS

        bot = BotClient("1:test")
        bot.on_update()(handle)

        def parse(raw):
            return BS(raw, bot)

        async def send(raw):
            bot.global_queue.put_nowait(parse(raw))
            await bot._process_update(bot.global_queue.get_nowait())
    else:
        from balethon.objects import Update as BT

        bot = lib.Client("1:test")

        @bot.on_message()
        async def receive(client, message):
            await handle(message)

        parse = BT.wrap

        async def send(raw):
            event = parse(raw).get_effective_update()
            event.bind(bot)
            await bot.dispatcher.propagate_chain(bot, bot, event)

    print(
        json.dumps(
            dict(
                name=name,
                python=platform.python_version(),
                version=getattr(lib, "__version__", None),
                startup=clock() - start,
                imports=imported - start,
            )
        ),
        flush=True,
    )
    for case in ["parse", "dispatch"]:
        for i in range(200):
            if case == "parse":
                parse(packet(i))
            else:
                await send(packet(i))
        for n in map(int, sys.argv[2:]):
            rates = []
            samples = []
            cpu = []
            for _repeat in range(5):
                hits = 0
                t = clock()
                c = time.process_time()
                for i in range(n):
                    if i % 100 == 0:
                        s = clock()
                    if case == "parse":
                        parse(packet(i))
                    else:
                        await send(packet(i))
                    if i % 100 == 0:
                        samples.append((clock() - s) * 1e6)
                elapsed = clock() - t
                cpu.append((time.process_time() - c) / elapsed * 100)
                assert case == "parse" or hits == n, hits
                rates.append(n / elapsed)
            samples.sort()
            print(
                json.dumps(
                    dict(
                        case=case,
                        n=n,
                        rates=rates,
                        median=statistics.median(rates),
                        mean_us=statistics.mean(samples),
                        cpu=statistics.mean(cpu),
                        percentiles=[samples[int(len(samples) * p)] for p in (0.5, 0.95, 0.99)],
                    )
                ),
                flush=True,
            )
        tracemalloc.start()
        retained = [parse(packet(i)) for i in range(1000)] if case == "parse" else []
        if not retained:
            for i in range(1000):
                await send(packet(i))
        print(
            json.dumps(dict(memory=case, peak_bytes=tracemalloc.get_traced_memory()[1])), flush=True
        )
        tracemalloc.stop()
        del retained


def peak_rss():
    if sys.platform != "win32":
        import resource

        value = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        return value if sys.platform == "darwin" else value * 1024
    import ctypes as ct

    class Counters(ct.Structure):
        _fields_ = [
            ("size", ct.c_uint32),
            ("faults", ct.c_uint32),
            ("peak", ct.c_size_t),
            ("other", ct.c_size_t * 7),
        ]

    counters = Counters()
    counters.size = ct.sizeof(counters)
    if not ct.windll.psapi.GetProcessMemoryInfo(ct.c_void_p(-1), ct.byref(counters), counters.size):
        raise ct.WinError()
    return counters.peak


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in {"baleropy", "bauson", "balethon"}:
        raise SystemExit("suite.py {baleropy,bauson,balethon} COUNT [COUNT ...]")
    asyncio.run(main())
    print(json.dumps({"peak_rss_bytes": peak_rss()}))
