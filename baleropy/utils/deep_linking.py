"""Bot links: ``https://ble.ir/<bot_username>?start=<payload>``.

Opening the link starts the bot and sends ``/start <payload>``; read it with
``CommandStart(deep_link=True)`` (``encoded=True`` if you used ``encode=True`` here).
"""

from __future__ import annotations

import base64
from typing import TYPE_CHECKING, Literal
from urllib.parse import quote, urlencode

if TYPE_CHECKING:
    from ..client.bot import Bot

BALE_DOMAIN = "ble.ir"


def encode_payload(payload: str) -> str:
    """URL-safe base64 without padding, so any text can travel in a link."""
    return base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")


def decode_payload(encoded: str) -> str:
    padded = encoded + "=" * (-len(encoded) % 4)
    return base64.urlsafe_b64decode(padded).decode()


def bot_link(username: str, payload: str | None = None, *, encode: bool = False) -> str:
    """Build the link from a username (with or without ``@``)."""
    link = f"https://{BALE_DOMAIN}/{username.lstrip('@')}"
    if payload is None:
        return link
    value = encode_payload(payload) if encode else payload
    return f"{link}?start={quote(value, safe='')}"


async def create_start_link(bot: Bot, payload: str | None = None, *, encode: bool = False) -> str:
    """Link that opens *this* bot (its username comes from ``getMe``)."""
    me = await bot.me()
    if not me.username:
        raise ValueError("The bot has no username, a link cannot be built")
    return bot_link(me.username, payload, encode=encode)


def group_link(username: str) -> str:
    """Open the group picker for a bot."""
    return bot_link(username) + "?startgroup"


def invite_link(token: str) -> str:
    """Build a Bale group invite link."""
    return f"https://{BALE_DOMAIN}/join/{quote(token, safe='')}"


def message_link(chat: int | str, message_id: int, date: int) -> str:
    """Use a numeric group id or public username to link a dated message."""
    target = f"post/{chat}" if isinstance(chat, int) else quote(chat.lstrip("@"), safe="")
    return f"https://{BALE_DOMAIN}/{target}/{message_id}/{date}"


def mini_app_link(
    username: str,
    start_param: str | None = None,
    *,
    short_name: str | None = None,
    mode: Literal["compact", "fullscreen"] | None = None,
) -> str:
    """Link the main Mini App or a named direct app."""
    url = bot_link(username)
    if short_name:
        if mode is not None:
            raise ValueError("mode applies to the main Mini App")
        url += "/" + quote(short_name, safe="")
        if start_param is None:
            return url
    url += "?startapp"
    if start_param is not None:
        url += "=" + quote(start_param, safe="")
    if mode is not None:
        if mode not in ("compact", "fullscreen"):
            raise ValueError("Invalid Mini App mode")
        url += "&mode=" + mode
    return url


def share_link(url: str, text: str | None = None) -> str:
    """Open Bale's share picker."""
    params = {"url": url}
    if text is not None:
        params["text"] = text
    return f"https://{BALE_DOMAIN}/share?" + urlencode(params, quote_via=quote)
