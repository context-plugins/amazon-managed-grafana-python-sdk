from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .saml_configuration import SamlConfiguration, SamlConfigurationDict


class WorkspacesAuthenticationRequest(SdkBaseModel):
    authentication_providers: list[str] = Field(alias="authenticationProviders")
    """Specifies whether this workspace uses SAML 2.0, IAM Identity Center, or both to authenticate users for using the
    Grafana console within a workspace. For more information, see User authentication in Amazon Managed Grafana ."""

    saml_configuration: Optional[SamlConfiguration] = Field(default=UNSET, alias="samlConfiguration")


class WorkspacesAuthenticationRequestDict(TypedDict):
    authentication_providers: list[str]
    saml_configuration: NotRequired[SamlConfigurationDict]
