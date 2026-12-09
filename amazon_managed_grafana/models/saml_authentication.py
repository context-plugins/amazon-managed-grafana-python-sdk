from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .saml_configuration import SamlConfiguration, SamlConfigurationDict


class SamlAuthentication(SdkBaseModel):
    status: str
    """Specifies whether the workspace's SAML configuration is complete."""

    configuration: Optional[SamlConfiguration] = UNSET


class SamlAuthenticationDict(TypedDict):
    status: str
    configuration: NotRequired[SamlConfigurationDict]
