from pydantic import model_validator

from ..types import Refund
from .base import BaleMethod


class RefundTransaction(BaleMethod[Refund]):
    """Call Bale refundTransaction endpoint."""

    __api_method__ = "refundTransaction"
    __returning__ = Refund
    user_id: int
    transaction_id: str
    amount: int | None = None

    @model_validator(mode="after")
    def check_amount(self) -> "RefundTransaction":
        if self.amount and self.amount < 1000:
            raise ValueError("Partial refunds require at least 1000 IRR")
        return self


class RefundStarPayment(BaleMethod[bool]):
    """Call Bale refundStarPayment endpoint."""

    __api_method__ = "refundStarPayment"
    __returning__ = bool
    user_id: int
    telegram_payment_charge_id: str


__all__ = ["RefundTransaction", "RefundStarPayment"]
