from .base import BoundObject


class ForumTopic(BoundObject):
    message_thread_id: int
    name: str


class ForumTopicCreated(BoundObject):
    """Topic creation service message. Bale does not specify mandatory fields."""

    name: str | None = None
