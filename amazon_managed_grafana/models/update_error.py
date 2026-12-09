from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .update_instruction import UpdateInstruction, UpdateInstructionDict


class UpdateError(SdkBaseModel):
    code: int
    """The error code."""

    message: str
    """The message for this error."""

    caused_by: UpdateInstruction = Field(alias="causedBy")


class UpdateErrorDict(TypedDict):
    code: int
    message: str
    caused_by: UpdateInstructionDict
