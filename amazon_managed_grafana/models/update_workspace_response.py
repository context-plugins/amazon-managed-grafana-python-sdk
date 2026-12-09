from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .workspace_description import WorkspaceDescription, WorkspaceDescriptionDict


class UpdateWorkspaceResponse(SdkBaseModel):
    workspace: WorkspaceDescription


class UpdateWorkspaceResponseDict(TypedDict):
    workspace: WorkspaceDescriptionDict
