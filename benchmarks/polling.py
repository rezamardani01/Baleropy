"""Timed polling with locally supplied pages of parsed updates."""

import asyncio
import json
from time import perf_counter

from baleropy import Bot, Dispatcher
from baleropy.types import Update


async def run(total, width):
    dp = Dispatcher()
    bot = Bot("1:dummy")
    updates = [Update(update_id=i) for i in range(total)]
    seen = set()

    async def fetch(offset, **kwargs):
        if offset == total:
            await dp.stop_polling()
            return []
        start = offset or 0
        return updates[start : start + 100]

    bot.get_updates = fetch

    @dp.unknown()
    async def process(event):
        seen.add(event.update_id)
        await asyncio.sleep(0)

    start = perf_counter()
    await dp.start_polling(bot, delete_webhook=False, max_concurrent_updates=width)
    elapsed = perf_counter() - start
    assert len(seen) == total
    return total / elapsed


async def main():
    for width in (4, 50):
        await run(500, width)
        rates = [await run(5000, width) for _ in range(5)]
        print(json.dumps(dict(width=width, rates=rates, median=sorted(rates)[2])))


if __name__ == "__main__":
    asyncio.run(main())
