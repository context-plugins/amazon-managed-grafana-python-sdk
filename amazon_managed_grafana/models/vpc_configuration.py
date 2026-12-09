from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class VpcConfiguration(SdkBaseModel):
    security_group_ids: list[str] = Field(alias="securityGroupIds")
    """The list of Amazon EC2 security group IDs attached to the Amazon VPC for your Grafana workspace to connect.
    Duplicates not allowed."""

    subnet_ids: list[str] = Field(alias="subnetIds")
    """The list of Amazon EC2 subnet IDs created in the Amazon VPC for your Grafana workspace to connect. Duplicates not
    allowed."""


class VpcConfigurationDict(TypedDict):
    security_group_ids: list[str]
    subnet_ids: list[str]
