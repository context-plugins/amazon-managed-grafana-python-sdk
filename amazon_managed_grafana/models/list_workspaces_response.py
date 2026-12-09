from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workspace_summary import WorkspaceSummary, WorkspaceSummaryDict


class ListWorkspacesResponse(SdkBaseModel):
    workspaces: list[WorkspaceSummary]
    """An array of structures that contain some information about the workspaces in the account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use when requesting the next set of workspaces."""


class ListWorkspacesResponseDict(TypedDict):
    workspaces: list[WorkspaceSummaryDict]
    next_token: NotRequired[str]
