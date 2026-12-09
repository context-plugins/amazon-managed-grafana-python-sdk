from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .workspace_description import WorkspaceDescription, WorkspaceDescriptionDict


class DeleteWorkspaceResponse(SdkBaseModel):
    workspace: WorkspaceDescription


class DeleteWorkspaceResponseDict(TypedDict):
    workspace: WorkspaceDescriptionDict
