from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ValidationExceptionField(SdkBaseModel):
    name: str
    """The name of the field that caused the validation error."""

    message: str
    """A message describing why this field couldn't be validated."""


class ValidationExceptionFieldDict(TypedDict):
    name: str
    message: str
