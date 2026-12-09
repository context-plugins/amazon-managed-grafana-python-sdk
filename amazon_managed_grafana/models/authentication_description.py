from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_sso_authentication import AwsSsoAuthentication, AwsSsoAuthenticationDict
from .saml_authentication import SamlAuthentication, SamlAuthenticationDict


class AuthenticationDescription(SdkBaseModel):
    providers: list[str]
    """Specifies whether this workspace uses IAM Identity Center, SAML, or both methods to authenticate users to use the
    Grafana console in the Amazon Managed Grafana workspace."""

    saml: Optional[SamlAuthentication] = UNSET
    aws_sso: Optional[AwsSsoAuthentication] = Field(default=UNSET, alias="awsSso")


class AuthenticationDescriptionDict(TypedDict):
    providers: list[str]
    saml: NotRequired[SamlAuthenticationDict]
    aws_sso: NotRequired[AwsSsoAuthenticationDict]
