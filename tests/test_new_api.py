import hmac
import time
from unittest.mock import AsyncMock, MagicMock
from uuid import uuid4

import pytest
from pydantic import ValidationError

from baleropy import Bot, safir
from baleropy import methods as m
from baleropy import types as t
from baleropy.utils import validate_init_data


@pytest.mark.parametrize(
    "call,wire,result",
    [
        (
            m.CreateForumTopic(chat_id=1, name="a"),
            "createForumTopic",
            {"name": "a", "message_thread_id": 2},
        ),
        (m.EditForumTopic(chat_id=1, message_thread_id=2), "editForumTopic", True),
        (m.DeleteForumTopic(chat_id=1, message_thread_id=2), "deleteForumTopic", True),
        (
            m.SetMyCommands(commands=[t.BotCommand(command="go", description="Go")]),
            "setMyCommands",
            True,
        ),
        (m.GetMyCommands(), "getMyCommands", []),
        (m.DeleteMyCommands(), "deleteMyCommands", True),
        (m.SetMySettings(has_topics_enabled=False), "setMySettings", True),
        (m.SetMyName(name="Test"), "setMyName", True),
        (m.GetMyName(), "getMyName", {"name": "Test"}),
        (m.SetMyDescription(description=""), "setMyDescription", True),
        (m.GetMyDescription(), "getMyDescription", {"description": ""}),
        (m.SetMyShortDescription(short_description=""), "setMyShortDescription", True),
        (m.GetMyShortDescription(), "getMyShortDescription", {"short_description": ""}),
        (m.RemoveMyProfilePhoto(), "removeMyProfilePhoto", True),
        (
            m.RefundTransaction(user_id=1, transaction_id="id"),
            "refundTransaction",
            {"id": "a", "user_id": 1, "amount": 1000},
        ),
        (
            m.RefundStarPayment(user_id=1, telegram_payment_charge_id="id"),
            "refundStarPayment",
            True,
        ),
        (
            m.GetWalletBalance(provider_token="x"),
            "getWalletBalance",
            {"balance": 0, "currency": "IRR", "daily_cashout_enabled": False},
        ),
        (m.GetWalletTransactions(provider_token="x"), "getWalletTransactions", {"records": []}),
        (
            m.Settlement(provider_token="x", request_id=str(uuid4())),
            "settlement",
            {"amount": 1, "iban": "x", "reference_id": 1, "fee_amount": 0, "currency": "IRR"},
        ),
        (
            m.InquireSettlement(provider_token="x", request_id=str(uuid4())),
            "inquireSettlement",
            {
                "status": "pending",
                "amount": 1,
                "reference_id": 1,
                "currency": "IRR",
                "created_at_unix_ms": 1,
            },
        ),
        (
            m.SetDailyCashout(provider_token="x", enabled=False),
            "setDailyCashout",
            {"enabled": False},
        ),
    ],
)
def test_contract(call, wire, result):
    assert call.__api_method__ == wire
    assert call.build_response(result) is not None
    assert None not in call.build_request()[0].values()


def test_photo_upload():
    file = t.BufferedInputFile(b"image")
    data, files = m.SetMyProfilePhoto(photo=t.InputProfilePhotoStatic(photo=file)).build_request()
    assert data == {"photo": {"type": "static", "photo": "attach://attached0"}}
    assert files == {"attached0": file}
    assert t.InlineKeyboardButton(text="off", disabled={}).disabled == {}


def test_wallet_validation():
    for args in (
        {"page_size": 0},
        {"page_number": 101},
        {"from_date": 1},
        {"from_date": 2, "to_date": 1},
    ):
        with pytest.raises(ValidationError):
            m.GetWalletTransactions(provider_token="secret", **args)
    assert "secret" not in repr(m.GetWalletBalance(provider_token="secret"))
    with pytest.raises(ValidationError):
        m.RefundTransaction(user_id=1, transaction_id="id", amount=999)
    with pytest.raises(ValidationError):
        m.Settlement(provider_token="secret", request_id="bad")


async def test_topic_context():
    method = m.GetUpdates()
    raw = [
        {
            "update_id": 1,
            "message": {
                "chat": {"id": 1, "type": "private"},
                "message_id": 1,
                "message_thread_id": 12,
                "forum_topic_created": {},
            },
        }
    ]
    for token in ("1:fake", "2:fake"):
        session = AsyncMock()
        bot = Bot(token, session=session)
        message = method.build_response(raw, bot)[0].message
        assert message.bot is bot and message.content_type == "forum_topic_created"
        await message.reply("ok")
        assert session.await_args.args[1].build_request()[0]["message_thread_id"] == 12


def test_miniapp():
    now = int(time.time())
    key = hmac.digest(b"WebAppData", b"token", "sha256")
    sig = hmac.digest(key, f"auth_date={now}\nuser={{}}".encode(), "sha256").hex()
    query = f"user=%7B%7D&auth_date={now}&hash={sig}"
    assert validate_init_data(query, "token")["user"] == "{}"
    for bad in [query + "&user=2", query + "1", query.replace("7B", "7C")]:
        with pytest.raises(ValueError):
            validate_init_data(bad, "token")


async def test_safir():
    session = MagicMock()
    response = session.post.return_value.__aenter__.return_value
    response.raise_for_status = MagicMock()
    response.read = AsyncMock(return_value=b'{"message_id":"1"}')
    client = safir.SafirClient(session, "key")
    req = safir.SendMessage(
        bot_id=1,
        phone_number="989000000000",
        request_id="id",
        message_data=safir.MessageData(message=safir.Message(text="ok")),
    )
    assert (await client.send_message(req)).message_id == "1"
    assert session.post.call_args.kwargs["json"]["request_id"] == "id"
    assert not session.post.call_args.kwargs["allow_redirects"]
    response.read.return_value = b'{"file_id":"2"}'
    assert (await client.upload_file(t.BufferedInputFile(b"data"))).file_id == "2"


def test_links_and_entities():
    from baleropy.utils import (
        group_link,
        invite_link,
        message_link,
        mini_app_link,
        share_link,
        short_text,
    )

    assert group_link("@bot").endswith("/bot?startgroup")
    assert invite_link("a/b").endswith("/join/a%2Fb")
    assert message_link(1, 2, 3).endswith("/post/1/2/3")
    assert mini_app_link("bot", "a+b", mode="compact").endswith("?startapp=a%2Bb&mode=compact")
    assert share_link("https://a", "x y").endswith("text=x%20y")
    assert "[title]body" in short_text("title", "body")
    assert t.MessageEntity(type="mention", offset=2, length=2).extract("🙂@x") == "@x"


def test_limits():
    from baleropy import Button

    assert Button.disabled("Closed").disabled == {}
    assert Button.inline("yes", "آ" * 32).callback_data
    with pytest.raises(ValueError):
        Button.inline("no", "آ" * 33)
    with pytest.raises(ValueError):
        m.GetUpdates(limit=101)
