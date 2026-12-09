from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str
    """A description of the error."""

    resource_id: str = Field(alias="resourceId")
    """The ID of the resource that is associated with the error."""

    resource_type: str = Field(alias="resourceType")
    """The type of the resource that is associated with the error."""

    service_code: str = Field(alias="serviceCode")
    """The value of a parameter in the request caused an error."""

    quota_code: str = Field(alias="quotaCode")
    """The ID of the service quota that was exceeded."""


class ServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
    service_code: str
    quota_code: str
