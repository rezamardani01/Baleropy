"""Longer response and serialization checks to investigate short-run variation."""

import json
from statistics import median
from timeit import repeat

from baleropy import Bot
from baleropy.client.session.base import BaseSession
from baleropy.methods import GetMe
from baleropy.types import Update

bot = Bot("1:dummy")
method = GetMe()
payload = b'{"ok":true,"result":{"id":42,"is_bot":true}}'
update = Update.model_validate(
    {
        "update_id": 1,
        "message": {
            "message_id": 1,
            "chat": {"id": 42, "type": "private"},
            "from": {"id": 42},
            "text": "hello",
        },
    },
    context={"bot": bot},
)
for case, fn in [
    ("response", lambda: BaseSession._parse(bot, method, 200, payload)),
    ("dump", lambda: update.model_dump_json(exclude_none=True)),
]:
    for _ in range(1000):
        fn()
    rates = [100000 / duration for duration in repeat(fn, number=100000, repeat=5)]
    print(json.dumps(dict(case=case, n=100000, rates=rates, median=median(rates))))
