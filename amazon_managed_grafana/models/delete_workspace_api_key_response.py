from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteWorkspaceApiKeyResponse(SdkBaseModel):
    key_name: str = Field(alias="keyName")
    """The name of the key that was deleted."""

    workspace_id: str = Field(alias="workspaceId")
    """The ID of the workspace where the key was deleted."""


class DeleteWorkspaceApiKeyResponseDict(TypedDict):
    key_name: str
    workspace_id: str
