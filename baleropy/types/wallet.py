from pydantic import Field

from .base import BaleObject


class WalletRecord(BaleObject):
    amount: int
    transaction_type: int
    date: int
    credit_debit: int = Field(default=0, alias="creditDebit")
    approval_code: int


class WalletTransactions(BaleObject):
    records: list[WalletRecord]


class WalletBalance(BaleObject):
    balance: int
    currency: str
    iban: str | None = None
    daily_cashout_enabled: bool


class SettlementResult(BaleObject):
    reference_id: str | int
    amount: int
    fee_amount: int
    currency: str
    iban: str


class SettlementStatus(BaleObject):
    status: str
    reference_id: str | int
    amount: int
    currency: str
    created_at_unix_ms: int


class DailyCashout(BaleObject):
    enabled: bool
