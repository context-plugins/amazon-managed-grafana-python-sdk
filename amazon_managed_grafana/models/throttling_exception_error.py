from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThrottlingExceptionError(SdkBaseModel):
    message: str
    """A description of the error."""

    service_code: Optional[str] = Field(default=UNSET, alias="serviceCode")
    """The ID of the service that is associated with the error."""

    quota_code: Optional[str] = Field(default=UNSET, alias="quotaCode")
    """The ID of the service quota that was exceeded."""

    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="retryAfterSeconds")
    """The value of a parameter in the request caused an error."""


class ThrottlingExceptionErrorDict(TypedDict):
    message: str
    service_code: NotRequired[str]
    quota_code: NotRequired[str]
    retry_after_seconds: NotRequired[int]
