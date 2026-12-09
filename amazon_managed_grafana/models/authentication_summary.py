from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuthenticationSummary(SdkBaseModel):
    providers: list[str]
    """Specifies whether the workspace uses SAML, IAM Identity Center, or both methods for user authentication."""

    saml_configuration_status: Optional[str] = Field(default=UNSET, alias="samlConfigurationStatus")
    """Specifies whether the workplace's user authentication method is fully configured."""


class AuthenticationSummaryDict(TypedDict):
    providers: list[str]
    saml_configuration_status: NotRequired[str]
