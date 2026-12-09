from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteWorkspaceServiceAccountTokenResponse(SdkBaseModel):
    token_id: str = Field(alias="tokenId")
    """The ID of the token that was deleted."""

    service_account_id: str = Field(alias="serviceAccountId")
    """The ID of the service account where the token was deleted."""

    workspace_id: str = Field(alias="workspaceId")
    """The ID of the workspace where the token was deleted."""


class DeleteWorkspaceServiceAccountTokenResponseDict(TypedDict):
    token_id: str
    service_account_id: str
    workspace_id: str
