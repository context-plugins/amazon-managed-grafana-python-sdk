from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WorkspacesApikeysRequest(SdkBaseModel):
    key_name: str = Field(alias="keyName")
    """Specifies the name of the key. Keynames must be unique to the workspace."""

    key_role: str = Field(alias="keyRole")
    """Specifies the permission level of the key. Valid values: ADMIN|EDITOR|VIEWER"""

    seconds_to_live: int = Field(alias="secondsToLive")
    """Specifies the time in seconds until the key expires. Keys can be valid for up to 30 days."""


class WorkspacesApikeysRequestDict(TypedDict):
    key_name: str
    key_role: str
    seconds_to_live: int
