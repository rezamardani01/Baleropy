from baleropy.dispatcher.event.handler import HandlerObject


async def test_filter_data_replaces_context_for_following_filter():
    async def handler(message):
        return message

    obj = HandlerObject(handler, [lambda event: {"role": "new"}, lambda role: role == "new"])
    assert await obj.check(1, role="old") == (True, {"role": "new"})
    assert await obj.call(1, message=2) == 2
    assert await obj.call(1) == 1


async def test_deep_chain_unwinds_in_reverse():
    from baleropy.dispatcher.middlewares.base import wrap_middlewares

    seen = []

    async def last(event, data):
        return len(seen)

    def layer(i):
        async def middleware(nxt, event, data):
            seen.append(i)
            result = await nxt(event, data)
            seen.append(-i)
            return result

        return middleware

    chain = wrap_middlewares([layer(i) for i in range(1000)], last)
    assert await chain(None, {}) == 1000
    assert seen == [*range(1000), *range(-999, 1)]
