from __future__ import annotations

from typing import TYPE_CHECKING, Any

from pydantic import BaseModel, ConfigDict

if TYPE_CHECKING:
    from ..client.bot import Bot


class BaleObject(BaseModel):
    """Base model of every Bale type. Unknown fields are kept, so API additions never break."""

    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
        use_enum_values=False,
        arbitrary_types_allowed=True,
        frozen=False,
    )


class BoundObject(BaleObject):
    """A Bale object that can remember the :class:`Bot` it was received through."""

    @property
    def _bot(self) -> Bot | None:
        # Keep the binding in Pydantic's copy-aware private store, outside
        # user-controlled extras. Unbound models need no private dictionary.
        private = self.__pydantic_private__
        return private.get("_bot") if private else None

    @_bot.setter
    def _bot(self, value: Bot | None) -> None:
        if self.__pydantic_private__ is None:
            object.__setattr__(self, "__pydantic_private__", {"_bot": value})
        else:
            self.__pydantic_private__["_bot"] = value

    @property
    def bot(self) -> Bot:
        bot = self._bot
        if bot is None:
            raise RuntimeError(f"{type(self).__name__} is not bound to a Bot instance")
        return bot

    def model_post_init(self, __context: Any) -> None:
        if __context is not None and __context.get("bot") is not None:
            self._bot = __context.get("bot")
