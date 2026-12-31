import logging

import pytest

from baleropy import Bot, Dispatcher
from baleropy.methods import GetMe
from baleropy.metrics import Metrics


async def test_metrics(caplog):
    dp = Dispatcher()
    bot = Bot("1:secret")
    metrics = Metrics(debug=True)
    dp.update.outer_middleware(metrics.update)
    dp.unknown.middleware(metrics.handler)

    @dp.unknown()
    async def fail():
        assert metrics.active == 1
        raise ValueError("private")

    with caplog.at_level(logging.DEBUG), pytest.raises(ValueError):
        await dp.feed_raw_update(bot, {"update_id": 1})
    assert metrics.active == 0
    assert metrics.handlers == metrics.failed_updates == metrics.updates == 1
    assert metrics.handler_seconds > 0
    assert "private" not in caplog.text and bot.token not in caplog.text

    async def send(bot, method):
        if metrics.successful_requests:
            raise ValueError
        return True

    assert await metrics.request(send, bot, GetMe())
    with pytest.raises(ValueError):
        await metrics.request(send, bot, GetMe())
    assert metrics.failed_requests == metrics.successful_requests == 1


async def test_webhook_does_not_log_exception_payload(caplog):
    from baleropy.types import Update
    from baleropy.webhook import SimpleRequestHandler

    dp = Dispatcher()
    bot = Bot("1:secret")

    @dp.unknown()
    async def crash():
        raise RuntimeError(bot.token)

    await SimpleRequestHandler(dp, bot)._feed(Update(update_id=42))
    assert "RuntimeError" in caplog.text and bot.token not in caplog.text
