from pydantic import Field

from ..types import (
    BotCommand,
    BotDescription,
    BotName,
    BotShortDescription,
    InputProfilePhoto,
)
from .base import BaleMethod


class SetMyCommands(BaleMethod[bool]):
    """Call Bale setMyCommands endpoint."""

    __api_method__ = "setMyCommands"
    __returning__ = bool
    commands: list[BotCommand]


class GetMyCommands(BaleMethod[list[BotCommand]]):
    """Call Bale getMyCommands endpoint."""

    __api_method__ = "getMyCommands"
    __returning__ = list[BotCommand]


class DeleteMyCommands(BaleMethod[bool]):
    """Call Bale deleteMyCommands endpoint."""

    __api_method__ = "deleteMyCommands"
    __returning__ = bool


class SetMySettings(BaleMethod[bool]):
    """Call Bale setMySettings endpoint."""

    __api_method__ = "setMySettings"
    __returning__ = bool
    can_join_groups: bool | None = None
    has_topics_enabled: bool | None = None
    allows_users_to_create_topics: bool | None = None


class SetMyName(BaleMethod[bool]):
    """Call Bale setMyName endpoint."""

    __api_method__ = "setMyName"
    __returning__ = bool
    name: str = Field(min_length=1, max_length=64)


class GetMyName(BaleMethod[BotName]):
    """Call Bale getMyName endpoint."""

    __api_method__ = "getMyName"
    __returning__ = BotName


class SetMyDescription(BaleMethod[bool]):
    """Call Bale setMyDescription endpoint."""

    __api_method__ = "setMyDescription"
    __returning__ = bool
    description: str | None = Field(default=None, max_length=512)


class GetMyDescription(BaleMethod[BotDescription]):
    """Call Bale getMyDescription endpoint."""

    __api_method__ = "getMyDescription"
    __returning__ = BotDescription


class SetMyShortDescription(BaleMethod[bool]):
    """Call Bale setMyShortDescription endpoint."""

    __api_method__ = "setMyShortDescription"
    __returning__ = bool
    short_description: str | None = Field(default=None, max_length=255)


class GetMyShortDescription(BaleMethod[BotShortDescription]):
    """Call Bale getMyShortDescription endpoint."""

    __api_method__ = "getMyShortDescription"
    __returning__ = BotShortDescription


class SetMyProfilePhoto(BaleMethod[bool]):
    """Call Bale setMyProfilePhoto endpoint."""

    __api_method__ = "setMyProfilePhoto"
    __returning__ = bool
    photo: InputProfilePhoto


class RemoveMyProfilePhoto(BaleMethod[bool]):
    """Call Bale removeMyProfilePhoto endpoint."""

    __api_method__ = "removeMyProfilePhoto"
    __returning__ = bool


__all__ = [
    "SetMyCommands",
    "GetMyCommands",
    "DeleteMyCommands",
    "SetMySettings",
    "SetMyName",
    "GetMyName",
    "SetMyDescription",
    "GetMyDescription",
    "SetMyShortDescription",
    "GetMyShortDescription",
    "SetMyProfilePhoto",
    "RemoveMyProfilePhoto",
]
