from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateWorkspaceApiKeyResponse(SdkBaseModel):
    key_name: str = Field(alias="keyName")
    """The name of the key that was created."""

    key: str
    """The key token. Use this value as a bearer token to authenticate HTTP requests to the workspace."""

    workspace_id: str = Field(alias="workspaceId")
    """The ID of the workspace that the key is valid for."""


class CreateWorkspaceApiKeyResponseDict(TypedDict):
    key_name: str
    key: str
    workspace_id: str
