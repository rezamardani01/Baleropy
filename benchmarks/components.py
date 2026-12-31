import asyncio
import gc
import json
import statistics
import time
import tracemalloc

from baleropy import Bot, Dispatcher, Router
from baleropy.client.session.base import BaseSession
from baleropy.fsm import MemoryStorage, StorageKey
from baleropy.methods import GetMe
from baleropy.types import Update


async def main():
    bot = Bot("1:test")
    raw = {
        "update_id": 1,
        "message": {
            "message_id": 1,
            "chat": {"id": 42, "type": "private"},
            "from": {"id": 42},
            "text": "hello",
        },
    }
    u = Update.model_validate(raw, context={"bot": bot})
    body = json.dumps(raw).encode()
    method = GetMe()
    storage = MemoryStorage()
    key = StorageKey(1, 1, 1)

    async def measure(label, fn, n=1000, sync=False):
        rates = []
        try:
            for j in range(6):
                t = time.perf_counter()
                for _ in range(n):
                    if sync:
                        fn()
                    else:
                        await fn()
                if j:
                    rates.append(n / (time.perf_counter() - t))
            print(json.dumps(dict(case=label, n=n, median=statistics.median(rates), rates=rates)))
        except RecursionError:
            print(json.dumps(dict(case=label, error="recursion")))

    for label, fn in [
        ("construct", lambda: Update.model_construct(update_id=1, message=u.message)),
        ("validate", lambda: Update.model_validate(raw)),
        ("json", lambda: Update.model_validate_json(body)),
        ("dump", lambda: u.model_dump_json(exclude_none=True)),
        (
            "response",
            lambda: BaseSession._parse(
                bot, method, 200, b'{"ok":true,"result":{"id":42,"is_bot":true}}'
            ),
        ),
    ]:
        await measure(label, fn, sync=True)
    await measure("fsm", lambda: storage.update_data(key, {"items": [1, 2]}))

    async def handle(message):
        return message.message_id

    async def layer(handler, event, data):
        return await handler(event, data)

    for mode in ("handlers", "middleware"):
        for count in (1, 10, 100, 1000):
            dp = Dispatcher()
            router = Router()
            dp.include_router(router)
            if mode == "handlers":
                for _ in range(count - 1):
                    router.message(lambda message: False)(handle)
            else:
                for _ in range(count):
                    router.message.middleware(layer)
            router.message()(handle)

            async def route(dp=dp):
                assert await dp.feed_update(bot, u) == 1

            await measure(f"{mode}-{count}", route, max(20, 10000 // count))
    dp = Dispatcher()
    dp.message()(handle)

    async def batch():
        assert await asyncio.gather(*(dp.feed_raw_update(bot, raw) for _ in range(32))) == [1] * 32

    await measure("batch32", batch, 100)
    tracemalloc.start()
    for i in range(3):
        for _ in range(5000):
            await dp.feed_raw_update(bot, raw)
        gc.collect()
        print(json.dumps(dict(after=(i + 1) * 5000, live=tracemalloc.get_traced_memory()[0])))


asyncio.run(main())
