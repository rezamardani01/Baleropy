"""Compare two local source trees with short alternating rounds."""

import asyncio
import importlib.util
import statistics
import sys
import time
from pathlib import Path


def load(name, tree):
    path = Path(tree) / "baleropy" / "__init__.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    bot = module.Bot("1:demo")
    dp = module.Dispatcher()
    router = module.Router()
    dp.include_router(router)

    @router.message(module.F.text, module.F.text == "hello")
    async def handle(message, bot, state):
        return message.message_id

    return bot, dp


async def main():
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
    cases = [load("previous", sys.argv[1]), load("current", sys.argv[2])]
    samples = [[], []]
    for i in range(22):
        for j in (i % 2, 1 - i % 2):
            bot, dp = cases[j]
            t = time.perf_counter()
            for _ in range(5000):
                assert await dp.feed_raw_update(bot, raw) == 1
            elapsed = time.perf_counter() - t
            if i >= 2:
                samples[j].append(5000 / elapsed)
    for values in samples:
        print(round(statistics.median(values)), round(min(values)), round(max(values)))
    print("paired ratio", statistics.median(b / a for a, b in zip(*samples, strict=True)))


if __name__ == "__main__":
    asyncio.run(main())
