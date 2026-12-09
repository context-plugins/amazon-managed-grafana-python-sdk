from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RoleValues(SdkBaseModel):
    editor: Optional[list[str]] = UNSET
    """A list of groups from the SAML assertion attribute to grant the Grafana Editor role to."""

    admin: Optional[list[str]] = UNSET
    """A list of groups from the SAML assertion attribute to grant the Grafana Admin role to."""


class RoleValuesDict(TypedDict):
    editor: NotRequired[list[str]]
    admin: NotRequired[list[str]]
