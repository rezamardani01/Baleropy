from baleropy.dispatcher.event.handler import HandlerObject


async def test_filter_data_replaces_context_for_following_filter():
    async def handler(message):
        return message

    obj = HandlerObject(handler, [lambda event: {"role": "new"}, lambda role: role == "new"])
    assert await obj.check(1, role="old") == (True, {"role": "new"})
    assert await obj.call(1, message=2) == 2
    assert await obj.call(1) == 1
