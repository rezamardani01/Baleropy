from __future__ import annotations

import abc
import asyncio
import json
import math
import random
import time
from collections.abc import AsyncIterator, Awaitable, Callable
from http import HTTPStatus
from typing import TYPE_CHECKING, Any, TypeVar

from ...exceptions import (
    BaleAPIError,
    BaleBadRequest,
    BaleForbidden,
    BaleNetworkError,
    BaleNotFound,
    BaleRetryAfter,
    BaleServerError,
    BaleUnauthorized,
    ClientDecodeError,
)
from ...methods.base import BaleMethod

if TYPE_CHECKING:
    from ..bot import Bot

T = TypeVar("T")

NextRequest = Callable[["Bot", BaleMethod[Any]], Awaitable[Any]]
RequestMiddleware = Callable[[NextRequest, "Bot", BaleMethod[Any]], Awaitable[Any]]

_ERRORS: dict[int, type[BaleAPIError]] = {
    HTTPStatus.BAD_REQUEST: BaleBadRequest,
    HTTPStatus.UNAUTHORIZED: BaleUnauthorized,
    HTTPStatus.FORBIDDEN: BaleForbidden,
    HTTPStatus.NOT_FOUND: BaleNotFound,
    HTTPStatus.TOO_MANY_REQUESTS: BaleRetryAfter,
}


_READS = frozenset(
    """
    getUpdates getWebhookInfo getMe getFile getStickerSet inquireTransaction getChat
    getChatAdministrators getChatMembersCount getChatMember getWalletTransactions
    getWalletBalance inquireSettlement getMyCommands getMyName getMyDescription
    getMyShortDescription
""".split()
)


class BaseSession(abc.ABC):
    """Transport layer. Implement :meth:`_send` to plug another HTTP client."""

    def __init__(
        self,
        timeout: float = 60.0,
        retry_on_flood: int = 60,
        max_flood_retries: int = 5,
        *,
        max_network_retries: int = 0,
        requests_per_second: float | None = None,
    ) -> None:
        """``retry_on_flood``: sleep and retry when Bale asks to wait at most this many seconds
        (``0`` disables); ``max_flood_retries`` bounds the attempts per request."""
        if requests_per_second is not None and (
            not math.isfinite(requests_per_second) or requests_per_second <= 0
        ):
            raise ValueError("requests_per_second must be positive and finite")
        self._interval = 1 / requests_per_second if requests_per_second else 0.0
        if max_network_retries < 0:
            raise ValueError("max_network_retries must be non-negative")
        self.max_network_retries = max_network_retries
        self.timeout = timeout
        self.retry_on_flood = retry_on_flood
        self.max_flood_retries = max_flood_retries
        self._blocked_until = 0.0
        self._middlewares: list[RequestMiddleware] = []

    def middleware(self, middleware: RequestMiddleware) -> RequestMiddleware:
        """Register an outgoing-request middleware (usable as a decorator)."""
        self._middlewares.append(middleware)
        return middleware

    @abc.abstractmethod
    async def _send(self, bot: Bot, method: BaleMethod[Any]) -> tuple[int, bytes]:
        """Perform the HTTP request and return ``(status, body)``."""

    @abc.abstractmethod
    def stream_content(self, url: str, chunk_size: int = 65536) -> AsyncIterator[bytes]:
        """Async-iterate over a file download."""

    @abc.abstractmethod
    async def close(self) -> None: ...

    async def __call__(self, bot: Bot, method: BaleMethod[T]) -> T:
        handler: NextRequest = self._request
        for middleware in reversed(self._middlewares):
            handler = _wrap(middleware, handler)
        return await handler(bot, method)  # type: ignore[no-any-return]

    @property
    def rate_limit_delay(self) -> float:
        return max(0.0, self._blocked_until - time.monotonic())

    async def _request(self, bot: Bot, method: BaleMethod[T]) -> T:
        attempts = failures = 0
        name = method.__api_method__
        while True:
            # a 429 pauses *every* request of this session, otherwise parallel handlers
            # would all retry at once and trigger the limit again
            while (delay := self.rate_limit_delay) > 0:  # noqa: ASYNC110 - moving deadline
                await asyncio.sleep(delay)
            if self._interval:
                self._blocked_until = time.monotonic() + self._interval
            try:
                status, body = await self._send(bot, method)
                return self._parse(bot, method, status, body)
            except (BaleNetworkError, BaleServerError):
                if failures >= self.max_network_retries or name not in _READS:
                    raise
                await asyncio.sleep(random.uniform(0, 0.25 * 2 ** min(failures, 5)))
                failures += 1
            except BaleRetryAfter as error:
                wait = max(1, error.retry_after or 1)
                if wait > self.retry_on_flood:
                    raise
                self._blocked_until = max(self._blocked_until, time.monotonic() + wait)
                if name not in _READS and name != "deleteWebhook":
                    raise
                attempts += 1
                if attempts > self.max_flood_retries:
                    raise

    @staticmethod
    def _parse(bot: Bot, method: BaleMethod[T], status: int, body: bytes) -> T:
        try:
            payload = json.loads(body)
        except ValueError as error:
            if status >= 500:
                raise BaleServerError(method.__api_method__, f"HTTP {status}", status) from error
            raise ClientDecodeError("Response is not valid JSON", error, body) from error
        if not isinstance(payload, dict) or not isinstance(payload.get("ok"), bool):
            if status >= 500:
                raise BaleServerError(method.__api_method__, f"HTTP {status}", status)
            raise ClientDecodeError(
                "Invalid response envelope", ValueError("Expected ok flag"), body
            )
        if status < 400 and payload.get("ok"):
            return method.build_response(payload.get("result"), bot)
        try:
            code = int(payload.get("error_code") or status)
            parameters = payload.get("parameters")
            if parameters is not None:
                if not isinstance(parameters, dict):
                    raise ValueError("Invalid parameters")
                if "retry_after" in parameters:
                    parameters["retry_after"] = int(parameters["retry_after"])
        except (ValueError, TypeError, OverflowError) as error:
            raise ClientDecodeError("Invalid Bale error metadata", error, body) from error
        error_cls = _ERRORS.get(code) or (BaleServerError if code >= 500 else BaleAPIError)
        raise error_cls(
            method.__api_method__,
            str(payload.get("description") or "unknown error").replace(bot.token, "[redacted]"),
            code,
            payload.get("parameters"),
        )

    async def __aenter__(self) -> BaseSession:
        return self

    async def __aexit__(self, *exc: object) -> None:
        await self.close()


def _wrap(middleware: RequestMiddleware, nxt: NextRequest) -> NextRequest:
    async def call(bot: Bot, method: BaleMethod[Any]) -> Any:
        return await middleware(nxt, bot, method)

    return call
