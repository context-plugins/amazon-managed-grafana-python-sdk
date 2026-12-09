from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AwsSsoAuthentication(SdkBaseModel):
    sso_client_id: Optional[str] = Field(default=UNSET, alias="ssoClientId")
    """The ID of the IAM Identity Center-managed application that is created by Amazon Managed Grafana."""


class AwsSsoAuthenticationDict(TypedDict):
    sso_client_id: NotRequired[str]
