from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeWorkspaceConfigurationResponse(SdkBaseModel):
    configuration: str
    """The configuration string for the workspace that you requested. For more information about the format and
    configuration options available, see Working in your Grafana workspace."""

    grafana_version: Optional[str] = Field(default=UNSET, alias="grafanaVersion")
    """The supported Grafana version for the workspace."""


class DescribeWorkspaceConfigurationResponseDict(TypedDict):
    configuration: str
    grafana_version: NotRequired[str]
