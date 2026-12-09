from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_summary import AuthenticationSummary, AuthenticationSummaryDict


class WorkspaceSummary(SdkBaseModel):
    created: str
    """The date that the workspace was created."""

    description: Optional[str] = UNSET
    """The customer-entered description of the workspace."""

    endpoint: str
    """The URL endpoint to use to access the Grafana console in the workspace."""

    grafana_version: str = Field(alias="grafanaVersion")
    """The Grafana version that the workspace is running."""

    id: str
    """The unique ID of the workspace."""

    modified: str
    """The most recent date that the workspace was modified."""

    name: Optional[str] = UNSET
    """The name of the workspace."""

    notification_destinations: Optional[list[str]] = Field(default=UNSET, alias="notificationDestinations")
    """The Amazon Web Services notification channels that Amazon Managed Grafana can automatically create IAM roles and
    permissions for, which allows Amazon Managed Grafana to use these channels."""

    status: str
    """The current status of the workspace."""

    authentication: AuthenticationSummary
    tags: Optional[dict[str, str]] = UNSET
    """The list of tags associated with the workspace."""

    license_type: Optional[str] = Field(default=UNSET, alias="licenseType")
    """Specifies whether this workspace has a full Grafana Enterprise license. Amazon Managed Grafana workspaces no
    longer support Grafana Enterprise free trials."""

    grafana_token: Optional[str] = Field(default=UNSET, alias="grafanaToken")
    """The token that ties this workspace to a Grafana Labs account. For more information, see Link your account with
    Grafana Labs."""


class WorkspaceSummaryDict(TypedDict):
    created: str
    description: NotRequired[str]
    endpoint: str
    grafana_version: str
    id: str
    modified: str
    name: NotRequired[str]
    notification_destinations: NotRequired[list[str]]
    status: str
    authentication: AuthenticationSummaryDict
    tags: NotRequired[dict[str, str]]
    license_type: NotRequired[str]
    grafana_token: NotRequired[str]
