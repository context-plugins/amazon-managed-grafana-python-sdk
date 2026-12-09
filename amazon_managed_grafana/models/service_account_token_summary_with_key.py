from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceAccountTokenSummaryWithKey(SdkBaseModel):
    id: str
    """The unique ID of the service account token."""

    name: str
    """The name of the service account token."""

    key: str
    """The key for the service account token. Used when making calls to the Grafana HTTP APIs to authenticate and
    authorize the requests."""


class ServiceAccountTokenSummaryWithKeyDict(TypedDict):
    id: str
    name: str
    key: str
