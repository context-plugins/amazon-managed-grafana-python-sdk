from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .permission_entry import PermissionEntry, PermissionEntryDict


class ListPermissionsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use in a subsequent ListPermissions operation to return the next set of results."""

    permissions: list[PermissionEntry]
    """The permissions returned by the operation."""


class ListPermissionsResponseDict(TypedDict):
    next_token: NotRequired[str]
    permissions: list[PermissionEntryDict]
