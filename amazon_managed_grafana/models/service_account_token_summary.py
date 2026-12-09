from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceAccountTokenSummary(SdkBaseModel):
    id: str
    """The unique ID of the service account token."""

    name: str
    """The name of the service account token."""

    created_at: str = Field(alias="createdAt")
    """When the service account token was created."""

    expires_at: str = Field(alias="expiresAt")
    """When the service account token will expire."""

    last_used_at: Optional[str] = Field(default=UNSET, alias="lastUsedAt")
    """The last time the token was used to authorize a Grafana HTTP API."""


class ServiceAccountTokenSummaryDict(TypedDict):
    id: str
    name: str
    created_at: str
    expires_at: str
    last_used_at: NotRequired[str]
