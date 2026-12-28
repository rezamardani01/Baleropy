"""Server-side Bale Mini App authentication."""

import hmac
import re
import time
from urllib.parse import parse_qsl


def validate_init_data(init_data: str, bot_token: str, *, max_age: int = 300) -> dict[str, str]:
    """Verify raw Bale.WebApp.initData and return decoded signed fields.

    Pass the original query string to the server. Keep the bot token server-side.
    """
    if not bot_token or max_age < 0 or len(init_data) > 65536:
        raise ValueError("Invalid Mini App parameters")
    pairs = parse_qsl(
        init_data, keep_blank_values=True, strict_parsing=True, errors="strict", max_num_fields=100
    )
    fields = dict(pairs)
    if len(fields) != len(pairs) or any(
        not re.fullmatch(r"[a-zA-Z0-9_]+", k) or "\n" in v or "\r" in v for k, v in pairs
    ):
        raise ValueError("Ambiguous Mini App fields")
    signature = fields.pop("hash", "")
    check = "\n".join(f"{key}={fields[key]}" for key in sorted(fields))
    key = hmac.digest(b"WebAppData", bot_token.encode(), "sha256")
    expected = hmac.digest(key, check.encode(), "sha256").hex()
    if not hmac.compare_digest(expected.encode(), signature.encode()):
        raise ValueError("Invalid Mini App signature")
    date = fields.get("auth_date", "")
    if not re.fullmatch("[0-9]{1,12}", date) or not 0 <= int(time.time()) - int(date) <= max_age:
        raise ValueError("Invalid Mini App timestamp")
    return fields
