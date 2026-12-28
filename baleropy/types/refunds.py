from .base import BaleObject


class Refund(BaleObject):
    id: str | int
    user_id: int
    amount: int
