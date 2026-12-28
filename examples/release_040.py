"""Run locally with python -m examples.release_040. All calls use a mock session."""

import asyncio
from unittest.mock import AsyncMock
from uuid import uuid4

from baleropy import Bot, Dispatcher, F
from baleropy.types import (
    BotCommand,
    BufferedInputFile,
    InlineKeyboardButton,
    InputProfilePhotoStatic,
)
from baleropy.utils import mini_app_link

TOKEN = "YOUR_BOT_TOKEN"


async def main() -> None:
    session = AsyncMock()
    bot = Bot(f"1:{TOKEN}", session=session)
    await bot.set_my_commands([BotCommand(command="help", description="Help")])
    await bot.get_my_commands()
    await bot.delete_my_commands()
    await bot.set_my_name("Shop")
    await bot.get_my_name()
    await bot.set_my_description("Welcome")
    await bot.get_my_description()
    await bot.set_my_short_description("Shop support")
    await bot.get_my_short_description()
    await bot.set_my_profile_photo(
        InputProfilePhotoStatic(photo=BufferedInputFile(b"demo", "bot.jpg"))
    )
    await bot.remove_my_profile_photo()
    await bot.set_my_settings(has_topics_enabled=True)
    await bot.create_forum_topic(1, "Orders")
    await bot.edit_forum_topic(1, 2, "Shipping")
    await bot.send_message(
        1,
        "Ready",
        message_thread_id=2,
        buttons=[[InlineKeyboardButton(text="Closed", disabled={}, callback_data="closed")]],
    )
    await bot.delete_forum_topic(1, 2)
    dp = Dispatcher()

    @dp.message(F.forum_topic_created)
    async def created(message):
        await message.answer("Welcome")

    await dp.feed_raw_update(
        bot,
        {
            "update_id": 1,
            "message": {
                "message_id": 1,
                "chat": {"type": "private", "id": 1},
                "message_thread_id": 2,
                "forum_topic_created": {},
            },
        },
    )
    # Separate mock purchases. Never refund the same order twice.
    await bot.refund_star_payment(1, "star-charge")
    await bot.refund_transaction(1, "irr-charge", 1000)
    await bot.get_wallet_balance("demo")
    await bot.get_wallet_transactions("demo", page_size=10)
    request_id = str(uuid4())
    # In production, persist the UUID before sending and inquire on uncertain results.
    await bot.settlement("demo", request_id)
    await bot.inquire_settlement("demo", request_id)
    await bot.set_daily_cashout("demo", False)
    print(mini_app_link("shop_bot", "order_10", mode="compact"))
    print([call.args[1].__api_method__ for call in session.await_args_list])


if __name__ == "__main__":
    asyncio.run(main())
