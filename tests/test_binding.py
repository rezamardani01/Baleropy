from copy import copy, deepcopy

import pytest
from pydantic import PrivateAttr, ValidationError

from baleropy import Bot
from baleropy.types import User


def test_binding_stays_private_and_survives_copy():
    bot = Bot("1:test")
    user = User.model_validate({"id": 1, "future": 2}, context={"bot": bot})
    assert user.bot is copy(user).bot is user.model_copy().bot is bot
    assert user.model_dump()["future"] == 2
    assert "_bot" not in dict(user)
    assert "1:test" not in user.model_dump_json()
    with pytest.raises(RuntimeError):
        _ = User.model_validate({"id": 1, "_bot": "fake"}).bot
    with pytest.raises(ValidationError):
        User.model_validate({"id": []})


def test_binding_preserves_subclass_private_attributes():
    class Custom(User):
        _items: list[int] = PrivateAttr(default_factory=list)

    user = Custom.model_validate({"id": 1}, context={"bot": "sentinel"})
    user._items.append(1)
    clone = deepcopy(user)
    assert clone.bot == "sentinel"
    assert clone._items == [1]
    assert clone._items is not user._items
