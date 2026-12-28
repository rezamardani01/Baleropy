from typing import Literal

from pydantic import Field

from .base import BaleObject
from .input_file import InputFile


class BotCommand(BaleObject):
    command: str = Field(pattern=r"^[a-zA-Z0-9_]{2,32}$")
    description: str = Field(min_length=1, max_length=256)


class BotName(BaleObject):
    name: str


class BotDescription(BaleObject):
    description: str


class BotShortDescription(BaleObject):
    short_description: str


class InputProfilePhotoStatic(BaleObject):
    type: Literal["static"] = "static"
    photo: InputFile


InputProfilePhoto = InputProfilePhotoStatic
