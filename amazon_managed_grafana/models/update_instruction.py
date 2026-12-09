from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .user import User, UserDict


class UpdateInstruction(SdkBaseModel):
    action: str
    """Specifies whether this update is to add or revoke role permissions."""

    role: str
    """The role to add or revoke for the user or the group specified in users."""

    users: list[User]
    """A structure that specifies the user or group to add or revoke the role for."""


class UpdateInstructionDict(TypedDict):
    action: str
    role: str
    users: list[UserDict]
