from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_account_summary import ServiceAccountSummary, ServiceAccountSummaryDict


class ListWorkspaceServiceAccountsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use when requesting the next set of service accounts."""

    service_accounts: list[ServiceAccountSummary] = Field(alias="serviceAccounts")
    """An array of structures containing information about the service accounts."""

    workspace_id: str = Field(alias="workspaceId")
    """The workspace to which the service accounts are associated."""


class ListWorkspaceServiceAccountsResponseDict(TypedDict):
    next_token: NotRequired[str]
    service_accounts: list[ServiceAccountSummaryDict]
    workspace_id: str
