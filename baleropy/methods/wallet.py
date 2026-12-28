from pydantic import Field, model_validator

from ..types import (
    DailyCashout,
    SettlementResult,
    SettlementStatus,
    WalletBalance,
    WalletTransactions,
)
from .base import BaleMethod


class GetWalletTransactions(BaleMethod[WalletTransactions]):
    """Call Bale getWalletTransactions endpoint."""

    __api_method__ = "getWalletTransactions"
    __returning__ = WalletTransactions
    provider_token: str = Field(repr=False, min_length=1)
    page_number: int | None = Field(default=None, ge=1, le=100)
    page_size: int | None = Field(default=None, ge=1, le=100)
    from_date: int | None = None
    to_date: int | None = None

    @model_validator(mode="after")
    def check_range(self) -> "GetWalletTransactions":
        if (self.from_date is None) != (self.to_date is None):
            raise ValueError("Supply both wallet dates in milliseconds")
        if (
            self.from_date is not None
            and self.to_date is not None
            and self.from_date > self.to_date
        ):
            raise ValueError("Wallet dates are reversed")
        return self


class GetWalletBalance(BaleMethod[WalletBalance]):
    """Call Bale getWalletBalance endpoint."""

    __api_method__ = "getWalletBalance"
    __returning__ = WalletBalance
    provider_token: str = Field(repr=False, min_length=1)


class Settlement(BaleMethod[SettlementResult]):
    """Call Bale settlement endpoint."""

    __api_method__ = "settlement"
    __returning__ = SettlementResult
    provider_token: str = Field(repr=False, min_length=1)
    request_id: str

    @model_validator(mode="after")
    def check_uuid(self) -> "Settlement":
        from uuid import UUID

        UUID(self.request_id)
        return self


class InquireSettlement(BaleMethod[SettlementStatus]):
    """Call Bale inquireSettlement endpoint."""

    __api_method__ = "inquireSettlement"
    __returning__ = SettlementStatus
    provider_token: str = Field(repr=False, min_length=1)
    request_id: str

    @model_validator(mode="after")
    def check_uuid(self) -> "InquireSettlement":
        from uuid import UUID

        UUID(self.request_id)
        return self


class SetDailyCashout(BaleMethod[DailyCashout]):
    """Call Bale setDailyCashout endpoint."""

    __api_method__ = "setDailyCashout"
    __returning__ = DailyCashout
    provider_token: str = Field(repr=False, min_length=1)
    enabled: bool


__all__ = [
    "GetWalletTransactions",
    "GetWalletBalance",
    "Settlement",
    "InquireSettlement",
    "SetDailyCashout",
]
