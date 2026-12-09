from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListVersionsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use in a subsequent ListVersions operation to return the next set of results."""

    grafana_versions: Optional[list[str]] = Field(default=UNSET, alias="grafanaVersions")
    """The Grafana versions available to create. If a workspace ID is included in the request, the Grafana versions to
    which this workspace can be upgraded."""


class ListVersionsResponseDict(TypedDict):
    next_token: NotRequired[str]
    grafana_versions: NotRequired[list[str]]
