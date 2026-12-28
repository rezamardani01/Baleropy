from __future__ import annotations

from pydantic import Field

from .base import BaleObject, BoundObject
from .chat import User
from .refunds import Refund


class LabeledPrice(BaleObject):
    label: str
    amount: int


class Invoice(BoundObject):
    title: str
    description: str
    total_amount: int


class SuccessfulPayment(BoundObject):
    currency: str
    total_amount: int
    invoice_payload: str
    telegram_payment_charge_id: str | None = None
    provider_payment_charge_id: str | None = None

    async def refund(self, user_id: int, amount: int | None = None) -> Refund:
        """Refund this charge to its payer. Omission requests a full refund."""
        if not self.telegram_payment_charge_id:
            raise ValueError("Missing payment charge id")
        return await self.bot.refund_transaction(user_id, self.telegram_payment_charge_id, amount)

    async def refund_star_payment(self, user_id: int) -> bool:
        """Request a full refund of this star charge."""
        if not self.telegram_payment_charge_id:
            raise ValueError("Missing payment charge id")
        return await self.bot.refund_star_payment(user_id, self.telegram_payment_charge_id)


class PreCheckoutQuery(BoundObject):
    id: str
    from_user: User = Field(alias="from")
    currency: str
    total_amount: int
    invoice_payload: str

    async def answer(self, ok: bool, error_message: str | None = None) -> bool:
        return await self.bot.answer_pre_checkout_query(self.id, ok, error_message)


class Transaction(BoundObject):
    id: str
    status: str
    userID: int | None = None
    amount: int | None = None
    provider_payment_charge_id: str | None = None
    createdAt: int | None = None


__all__ = [
    "Invoice",
    "LabeledPrice",
    "PreCheckoutQuery",
    "SuccessfulPayment",
    "Transaction",
]
