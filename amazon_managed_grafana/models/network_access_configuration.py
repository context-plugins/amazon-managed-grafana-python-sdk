from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NetworkAccessConfiguration(SdkBaseModel):
    prefix_list_ids: list[str] = Field(alias="prefixListIds")
    """An array of prefix list IDs. A prefix list is a list of CIDR ranges of IP addresses. The IP addresses specified
    are allowed to access your workspace. If the list is not included in the configuration (passed an empty array) then
    no IP addresses are allowed to access the workspace. You create a prefix list using the Amazon VPC console. Prefix
    list IDs have the format pl-1a2b3c4d . For more information about prefix lists, see Group CIDR blocks using managed
    prefix listsin the Amazon Virtual Private Cloud User Guide."""

    vpce_ids: list[str] = Field(alias="vpceIds")
    """An array of Amazon VPC endpoint IDs for the workspace. You can create VPC endpoints to your Amazon Managed
    Grafana workspace for access from within a VPC. If a NetworkAccessConfiguration is specified then only VPC endpoints
    specified here are allowed to access the workspace. If you pass in an empty array of strings, then no VPCs are
    allowed to access the workspace. VPC endpoint IDs have the format vpce-1a2b3c4d . For more information about
    creating an interface VPC endpoint, see Interface VPC endpoints in the Amazon Managed Grafana User Guide. The only
    VPC endpoints that can be specified here"""


class NetworkAccessConfigurationDict(TypedDict):
    prefix_list_ids: list[str]
    vpce_ids: list[str]
