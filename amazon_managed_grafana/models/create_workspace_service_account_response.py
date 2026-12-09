from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateWorkspaceServiceAccountResponse(SdkBaseModel):
    id: str
    """The ID of the service account."""

    name: str
    """The name of the service account."""

    grafana_role: str = Field(alias="grafanaRole")
    """The permission level given to the service account."""

    workspace_id: str = Field(alias="workspaceId")
    """The workspace with which the service account is associated."""


class CreateWorkspaceServiceAccountResponseDict(TypedDict):
    id: str
    name: str
    grafana_role: str
    workspace_id: str
