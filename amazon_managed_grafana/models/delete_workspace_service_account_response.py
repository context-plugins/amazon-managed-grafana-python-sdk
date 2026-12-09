from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteWorkspaceServiceAccountResponse(SdkBaseModel):
    service_account_id: str = Field(alias="serviceAccountId")
    """The ID of the service account deleted."""

    workspace_id: str = Field(alias="workspaceId")
    """The ID of the workspace where the service account was deleted."""


class DeleteWorkspaceServiceAccountResponseDict(TypedDict):
    service_account_id: str
    workspace_id: str
