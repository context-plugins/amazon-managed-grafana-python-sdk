from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WorkspacesServiceaccountsRequest(SdkBaseModel):
    name: str
    """A name for the service account. The name must be unique within the workspace, as it determines the ID associated
    with the service account."""

    grafana_role: str = Field(alias="grafanaRole")
    """The permission level to use for this service account. For more information about the roles and the permissions
    each has, see User roles in the Amazon Managed Grafana User Guide."""


class WorkspacesServiceaccountsRequestDict(TypedDict):
    name: str
    grafana_role: str
