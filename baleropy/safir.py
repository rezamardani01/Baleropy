"""Bale Safir v3. Supply a reusable aiohttp session owned by the caller."""

from typing import Any

import aiohttp
from pydantic import BaseModel, ConfigDict, Field, model_validator

from .types import InputFile, WebAppInfo


class _Input(BaseModel):
    model_config = ConfigDict(extra="forbid", hide_input_in_errors=True)


class Button(_Input):
    text: str
    url: str | None = None
    web_app: WebAppInfo | None = None
    copy_text: str | None = None

    @model_validator(mode="after")
    def check_action(self) -> "Button":
        if not (self.url or self.web_app or self.copy_text):
            raise ValueError("Missing Safir button action")
        return self


class ReplyMarkup(_Input):
    inline_keyboard: list[list[Button]]


class Message(_Input):
    text: str | None = None
    file_id: str | None = None
    copy_text: str | None = None
    reply_markup: ReplyMarkup | None = None


class OTPMessage(_Input):
    otp: str = Field(pattern="^[0-9]+$", repr=False)


class MessageData(_Input):
    message: Message | None = None
    otp_message: OTPMessage | None = None
    is_secure: bool | None = None

    @model_validator(mode="after")
    def check_content(self) -> "MessageData":
        if not self.message and not self.otp_message:
            raise ValueError("Missing Safir content")
        return self


class SendMessage(_Input):
    bot_id: int
    phone_number: str = Field(pattern=r"^\+?98[0-9]{10}$", repr=False)
    message_data: MessageData
    request_id: str | None = None


class ErrorInfo(BaseModel):
    phone_number: str | None = Field(default=None, repr=False)
    code: int
    description: str


class SendResult(BaseModel):
    message_id: str | None = None
    error_data: list[ErrorInfo] = Field(default_factory=list)


class UploadResult(BaseModel):
    file_id: str | None = None
    error: ErrorInfo | None = None


class SafirClient:
    """Safir uses an organization access key, separate from the Bot API token."""

    def __init__(self, session: aiohttp.ClientSession, access_key: str) -> None:
        self._session = session
        self._key = access_key

    async def _post(self, method: str, **kwargs: Any) -> bytes:
        async with self._session.post(
            "https://safir.bale.ai/api/v3/" + method,
            headers={"api-access-key": self._key},
            allow_redirects=False,
            **kwargs,
        ) as response:
            response.raise_for_status()
            return await response.read()

    async def send_message(self, request: SendMessage) -> SendResult:
        """Send once. Reuse request_id for an intentional retry."""
        raw = await self._post("send_message", json=request.model_dump(exclude_none=True))
        result = SendResult.model_validate_json(raw)
        if not result.message_id and not result.error_data:
            raise ValueError("Missing Safir message result")
        return result

    async def upload_file(self, file: InputFile) -> UploadResult:
        """Stream a Safir multipart upload."""
        form = aiohttp.FormData()
        form.add_field(
            "file", aiohttp.payload.AsyncIterablePayload(file.chunks()), filename=file.filename
        )
        result = UploadResult.model_validate_json(await self._post("upload_file", data=form))
        if not result.file_id and not result.error:
            raise ValueError("Missing Safir upload result")
        return result


__all__ = [
    "Button",
    "ReplyMarkup",
    "Message",
    "OTPMessage",
    "MessageData",
    "SendMessage",
    "ErrorInfo",
    "SendResult",
    "UploadResult",
    "SafirClient",
]
