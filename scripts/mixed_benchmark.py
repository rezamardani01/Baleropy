"""Run with PYTHONPATH set to the checkout to measure."""

import asyncio
import time

start = time.perf_counter()
from baleropy import Bot, Dispatcher, __version__  # noqa: E402

print(__version__, round(time.perf_counter() - start, 4))
bot = Bot("1:test")
dp = Dispatcher()


async def layer(handler, event, data):
    data["depth"] = data.get("depth", 0) + 1
    return await handler(event, data)


for _ in range(3):
    dp.update.outer_middleware(layer)


@dp.message()
@dp.callback_query()
async def handle(event_update, state, depth):
    assert depth == 3
    await state.update_data(last=event_update.update_id)
    return event_update.update_id


async def once(i):
    user = {"id": i % 64 + 1}
    msg = {
        "chat": {"id": user["id"], "type": "private"},
        "from": user,
        "message_id": i,
        "text": "test",
    }
    body = (
        {"message": msg}
        if i % 2
        else {"callback_query": {"id": str(i), "from": user, "message": msg, "data": "go"}}
    )
    return await dp.feed_raw_update(bot, {"update_id": i, **body})


async def main():
    for width in (1, 32):
        for _ in range(3):
            n = 10000
            t = time.perf_counter()
            for i in range(0, n, width):
                ids = range(i, min(n, i + width))
                results = (
                    [await once(i)] if width == 1 else await asyncio.gather(*(once(j) for j in ids))
                )
                assert results == list(ids)
            print(width, round(n / (time.perf_counter() - t)))


asyncio.run(main())
