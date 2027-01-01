import asyncio
from unittest.mock import AsyncMock, MagicMock

import pytest

from baleropy import Bot, Dispatcher
from baleropy.fsm.storage.base import StorageKey
from baleropy.fsm.storage.memory import MemoryStorage
from baleropy.types import File
from baleropy.webhook.aiohttp_server import SimpleRequestHandler


async def test_webhook_pressure():
    dp = Dispatcher()
    gate = asyncio.Event()

    @dp.unknown()
    async def wait():
        await gate.wait()

    hook = SimpleRequestHandler(dp, Bot("1:fake"), max_background_tasks=1)
    request = MagicMock()
    request.read = AsyncMock(return_value=b'{"update_id":1}')
    assert (await hook.handle(request)).status == 200
    assert (await hook.handle(request)).status == 503
    gate.set()
    await hook._on_shutdown(MagicMock())
    assert not hook._tasks


async def test_memory_cleanup():
    store = MemoryStorage()
    for i in range(1000):
        key = StorageKey(1, i, i)
        await store.set_state(key, "ok")
        await store.set_data(key, {"id": i})
        await store.set_state(key, None)
        assert await store.get_data(key) == {"id": i}
        await store.set_data(key, {})
    assert len(store.storage) == 0


async def test_partial_download(tmp_path):
    bot = Bot("1:fake", session=MagicMock())

    async def chunks(*args):
        yield b"partial"
        raise OSError("disconnect")

    bot.session.stream_content = chunks
    target = tmp_path / "file"
    target.write_bytes(b"old")
    with pytest.raises(OSError):
        await bot.download(File(file_id="1", file_unique_id="1", file_path="data"), target)
    assert target.read_bytes() == b"old"
    assert list(tmp_path.iterdir()) == [target]


async def test_polling_pressure():
    bot = Bot("1:fake", session=MagicMock())
    dp = Dispatcher()
    from baleropy.types import Update

    pending = [Update(update_id=i) for i in range(1000)]
    seen = []

    async def poll(**kwargs):
        if kwargs["offset"] is None:
            return pending[::-1] + [pending[-1]]
        assert kwargs["offset"] == 1000
        await dp.stop_polling()
        return []

    bot.get_updates = poll

    @dp.unknown()
    async def consume(event):
        assert len(dp._tasks) <= 4
        await asyncio.sleep(0)
        seen.append(event.update_id)

    await asyncio.wait_for(
        dp.start_polling(
            bot, max_concurrent_updates=4, delete_webhook=False, close_bot_session=False
        ),
        10,
    )
    assert sorted(seen) == list(range(1000))


async def test_redis_merge_and_ttl():
    fake = pytest.importorskip("fakeredis.aioredis")
    from baleropy.fsm.storage.redis import RedisStorage

    redis = fake.FakeRedis()
    store = RedisStorage(redis, data_ttl=90)
    key = StorageKey(1, 2, 3)
    try:
        await asyncio.gather(*(store.update_data(key, {str(i): i}) for i in range(5)))
        assert await store.get_data(key) == {str(i): i for i in range(5)}
        assert 0 < await redis.ttl(store._key(key, "data")) <= 90
        assert not await store.get_data(StorageKey(2, 2, 3))
    finally:
        await store.close()


async def test_pollers_close_after_failure():
    from baleropy.exceptions import BaleUnauthorized

    dp = Dispatcher()
    a, b = Bot("1:fake", session=AsyncMock()), Bot("2:fake", session=AsyncMock())
    running = asyncio.Event()
    stopped = asyncio.Event()

    async def slow(**kwargs):
        running.set()
        try:
            await asyncio.Event().wait()
        finally:
            stopped.set()

    async def fail(**kwargs):
        await running.wait()
        raise BaleUnauthorized("getUpdates", "bad", 401)

    a.get_updates = slow
    b.get_updates = fail
    with pytest.raises(BaleUnauthorized):
        await asyncio.wait_for(dp.start_polling(a, b, delete_webhook=False), 3)
    assert stopped.is_set()
    for bot in (a, b):
        bot.session.close.assert_awaited_once()


async def test_webhook_size_and_shutdown():
    hook = SimpleRequestHandler(Dispatcher(), Bot("1:fake"), max_payload_bytes=10)
    request = MagicMock(content_length=11)
    request.read = AsyncMock(return_value=b"x" * 11)
    assert (await hook.handle(request)).status == 413
    request.read.assert_not_called()
    request.content_length = None
    assert (await hook.handle(request)).status == 413
    await hook._on_shutdown(MagicMock())
    assert (await hook.handle(request)).status == 503
    request.read.assert_awaited_once()


async def test_poll_slot_returned_on_cancellation():
    dp = Dispatcher()
    await dp._semaphore.acquire()
    task = asyncio.create_task(asyncio.sleep(60))
    dp._tasks.add(task)
    task.add_done_callback(dp._finished)
    assert dp.active_polling_tasks == 1
    task.cancel()
    await asyncio.gather(task, return_exceptions=True)
    assert dp.active_polling_tasks == 0
    for _ in range(50):
        await asyncio.wait_for(dp._semaphore.acquire(), 1)
