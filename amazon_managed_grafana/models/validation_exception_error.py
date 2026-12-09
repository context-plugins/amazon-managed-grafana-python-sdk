from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class ValidationExceptionError(SdkBaseModel):
    message: str
    """A description of the error."""

    reason: str
    """The reason that the operation failed."""

    field_list: Optional[list[ValidationExceptionField]] = Field(default=UNSET, alias="fieldList")
    """A list of fields that might be associated with the error."""


class ValidationExceptionErrorDict(TypedDict):
    message: str
    reason: str
    field_list: NotRequired[list[ValidationExceptionFieldDict]]
