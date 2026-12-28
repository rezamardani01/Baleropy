from pydantic import Field

from ..types import ForumTopic
from .base import BaleMethod


class CreateForumTopic(BaleMethod[ForumTopic]):
    """Call Bale createForumTopic endpoint."""

    __api_method__ = "createForumTopic"
    __returning__ = ForumTopic
    chat_id: int | str
    name: str = Field(min_length=1, max_length=64)


class EditForumTopic(BaleMethod[bool]):
    """Call Bale editForumTopic endpoint."""

    __api_method__ = "editForumTopic"
    __returning__ = bool
    chat_id: int | str
    message_thread_id: int
    name: str | None = Field(default=None, max_length=64)


class DeleteForumTopic(BaleMethod[bool]):
    """Call Bale deleteForumTopic endpoint."""

    __api_method__ = "deleteForumTopic"
    __returning__ = bool
    chat_id: int | str
    message_thread_id: int


__all__ = ["CreateForumTopic", "EditForumTopic", "DeleteForumTopic"]
