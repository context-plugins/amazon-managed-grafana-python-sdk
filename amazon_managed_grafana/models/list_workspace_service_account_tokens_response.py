from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_account_token_summary import ServiceAccountTokenSummary, ServiceAccountTokenSummaryDict


class ListWorkspaceServiceAccountTokensResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use when requesting the next set of service accounts."""

    service_account_tokens: list[ServiceAccountTokenSummary] = Field(alias="serviceAccountTokens")
    """An array of structures containing information about the tokens."""

    service_account_id: str = Field(alias="serviceAccountId")
    """The ID of the service account where the tokens reside."""

    workspace_id: str = Field(alias="workspaceId")
    """The ID of the workspace where the tokens reside."""


class ListWorkspaceServiceAccountTokensResponseDict(TypedDict):
    next_token: NotRequired[str]
    service_account_tokens: list[ServiceAccountTokenSummaryDict]
    service_account_id: str
    workspace_id: str
