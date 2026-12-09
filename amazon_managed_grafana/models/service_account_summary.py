from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceAccountSummary(SdkBaseModel):
    id: str
    """The unique ID of the service account."""

    name: str
    """The name of the service account."""

    is_disabled: str = Field(alias="isDisabled")
    """Returns true if the service account is disabled. Service accounts can be disabled and enabled in the Amazon
    Managed Grafana console."""

    grafana_role: str = Field(alias="grafanaRole")
    """The role of the service account, which sets the permission level used when calling Grafana APIs."""


class ServiceAccountSummaryDict(TypedDict):
    id: str
    name: str
    is_disabled: str
    grafana_role: str
