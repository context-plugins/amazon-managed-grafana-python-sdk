from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WorkspacesConfigurationRequest(SdkBaseModel):
    configuration: str
    """The new configuration string for the workspace. For more information about the format and configuration options
    available, see Working in your Grafana workspace."""

    grafana_version: Optional[str] = Field(default=UNSET, alias="grafanaVersion")
    """Specifies the version of Grafana to support in the workspace. If not specified, keeps the current version of the
    workspace. Can only be used to upgrade (for example, from 8.4 to 9.4), not downgrade (for example, from 9.4 to 8.4).
    To know what versions are available to upgrade to for a specific workspace, see the ListVersions operation."""


class WorkspacesConfigurationRequestDict(TypedDict):
    configuration: str
    grafana_version: NotRequired[str]
