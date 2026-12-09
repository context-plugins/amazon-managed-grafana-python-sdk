from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConflictExceptionError(SdkBaseModel):
    message: str
    """A description of the error."""

    resource_id: str = Field(alias="resourceId")
    """The ID of the resource that is associated with the error."""

    resource_type: str = Field(alias="resourceType")
    """The type of the resource that is associated with the error."""


class ConflictExceptionErrorDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
