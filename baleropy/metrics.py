"""Opt-in, constant-space telemetry for one event loop."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from time import perf_counter
from typing import Any

from .client.bot import Bot
from .client.session.base import NextRequest
from .dispatcher.event.bases import Data, NextHandler
from .methods.base import BaleMethod

log = logging.getLogger("baleropy.metrics")


@dataclass(slots=True)
class Metrics:
    debug: bool = False
    updates: int = 0
    active: int = 0
    failed_updates: int = 0
    handler_seconds: float = 0
    handlers: int = 0
    successful_requests: int = 0
    failed_requests: int = 0

    async def update(self, nxt: NextHandler, event: Any, data: Data) -> Any:
        self.active += 1
        try:
            return await nxt(event, data)
        except Exception:
            self.failed_updates += 1
            raise
        finally:
            self.active -= 1
            self.updates += 1

    async def handler(self, nxt: NextHandler, event: Any, data: Data) -> Any:
        start = perf_counter()
        try:
            return await nxt(event, data)
        finally:
            elapsed = perf_counter() - start
            self.handler_seconds += elapsed
            self.handlers += 1
            if self.debug:
                log.debug("handler finished", extra={"duration_seconds": elapsed})

    async def request(self, nxt: NextRequest, bot: Bot, method: BaleMethod[Any]) -> Any:
        try:
            result = await nxt(bot, method)
        except Exception:
            self.failed_requests += 1
            raise
        self.successful_requests += 1
        return result
