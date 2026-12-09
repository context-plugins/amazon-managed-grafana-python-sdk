from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .workspace_description import WorkspaceDescription, WorkspaceDescriptionDict


class AssociateLicenseResponse(SdkBaseModel):
    workspace: WorkspaceDescription


class AssociateLicenseResponseDict(TypedDict):
    workspace: WorkspaceDescriptionDict
