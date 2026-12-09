from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .service_account_token_summary_with_key import (
    ServiceAccountTokenSummaryWithKey,
    ServiceAccountTokenSummaryWithKeyDict,
)


class CreateWorkspaceServiceAccountTokenResponse(SdkBaseModel):
    service_account_token: ServiceAccountTokenSummaryWithKey = Field(alias="serviceAccountToken")
    service_account_id: str = Field(alias="serviceAccountId")
    """The ID of the service account where the token was created."""

    workspace_id: str = Field(alias="workspaceId")
    """The ID of the workspace where the token was created."""


class CreateWorkspaceServiceAccountTokenResponseDict(TypedDict):
    service_account_token: ServiceAccountTokenSummaryWithKeyDict
    service_account_id: str
    workspace_id: str
