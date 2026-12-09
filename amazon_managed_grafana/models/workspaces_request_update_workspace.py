from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_access_configuration import NetworkAccessConfiguration, NetworkAccessConfigurationDict
from .vpc_configuration import VpcConfiguration, VpcConfigurationDict


class WorkspacesRequestUpdateWorkspace(SdkBaseModel):
    account_access_type: Optional[str] = Field(default=UNSET, alias="accountAccessType")
    """Specifies whether the workspace can access Amazon Web Services resources in this Amazon Web Services account
    only, or whether it can also access Amazon Web Services resources in other accounts in the same organization. If you
    specify ORGANIZATION, you must specify which organizational units the workspace can access in the
    workspaceOrganizationalUnits parameter."""

    organization_role_name: Optional[str] = Field(default=UNSET, alias="organizationRoleName")
    """The name of an IAM role that already exists to use to access resources through Organizations. This can only be
    used with a workspace that has the permissionType set to CUSTOMER_MANAGED."""

    permission_type: Optional[str] = Field(default=UNSET, alias="permissionType")
    """Use this parameter if you want to change a workspace from SERVICE_MANAGED to CUSTOMER_MANAGED. This allows you to
    manage the permissions that the workspace uses to access datasources and notification channels. If the workspace is
    in a member Amazon Web Services account of an organization, and that account is not a delegated administrator
    account, and you want the workspace to access data sources in other Amazon Web Services accounts in the
    organization, you must choose CUSTOMER_MANAGED. If you specify this as CUSTOMER_MANAGED, you must also specify a
    workspaceRoleArn that the workspace will us"""

    stack_set_name: Optional[str] = Field(default=UNSET, alias="stackSetName")
    """The name of the CloudFormation stack set to use to generate IAM roles to be used for this workspace."""

    workspace_data_sources: Optional[list[str]] = Field(default=UNSET, alias="workspaceDataSources")
    """This parameter is for internal use only, and should not be used."""

    workspace_description: Optional[str] = Field(default=UNSET, alias="workspaceDescription")
    """A description for the workspace. This is used only to help you identify this workspace."""

    workspace_name: Optional[str] = Field(default=UNSET, alias="workspaceName")
    """A new name for the workspace to update."""

    workspace_notification_destinations: Optional[list[str]] = Field(
        default=UNSET, alias="workspaceNotificationDestinations"
    )
    """Specify the Amazon Web Services notification channels that you plan to use in this workspace. Specifying these
    data sources here enables Amazon Managed Grafana to create IAM roles and permissions that allow Amazon Managed
    Grafana to use these channels."""

    workspace_organizational_units: Optional[list[str]] = Field(default=UNSET, alias="workspaceOrganizationalUnits")
    """Specifies the organizational units that this workspace is allowed to use data sources from, if this workspace is
    in an account that is part of an organization."""

    workspace_role_arn: Optional[str] = Field(default=UNSET, alias="workspaceRoleArn")
    """Specifies an IAM role that grants permissions to Amazon Web Services resources that the workspace accesses, such
    as data sources and notification channels. If this workspace has permissionType CUSTOMER_MANAGED, then this role is
    required."""

    vpc_configuration: Optional[VpcConfiguration] = Field(default=UNSET, alias="vpcConfiguration")
    remove_vpc_configuration: Optional[bool] = Field(default=UNSET, alias="removeVpcConfiguration")
    """Whether to remove the VPC configuration from the workspace. Setting this to true and providing a vpcConfiguration
    to set will return an error."""

    network_access_control: Optional[NetworkAccessConfiguration] = Field(default=UNSET, alias="networkAccessControl")
    remove_network_access_configuration: Optional[bool] = Field(default=UNSET, alias="removeNetworkAccessConfiguration")
    """Whether to remove the network access configuration from the workspace. Setting this to true and providing a
    networkAccessControl to set will return an error. If you remove this configuration by setting this to true, then all
    IP addresses and VPC endpoints will be allowed. Standard Grafana authentication and authorization will still be
    required."""

    ip_address_type: Optional[str] = Field(default=UNSET, alias="ipAddressType")
    """Specifies whether the workspace supports IPv4 only, or IPv4 and IPv6. Valid values are IPv4 and DualStack. For
    more information about IP address types, see Network access control."""


class WorkspacesRequestUpdateWorkspaceDict(TypedDict):
    account_access_type: NotRequired[str]
    organization_role_name: NotRequired[str]
    permission_type: NotRequired[str]
    stack_set_name: NotRequired[str]
    workspace_data_sources: NotRequired[list[str]]
    workspace_description: NotRequired[str]
    workspace_name: NotRequired[str]
    workspace_notification_destinations: NotRequired[list[str]]
    workspace_organizational_units: NotRequired[list[str]]
    workspace_role_arn: NotRequired[str]
    vpc_configuration: NotRequired[VpcConfigurationDict]
    remove_vpc_configuration: NotRequired[bool]
    network_access_control: NotRequired[NetworkAccessConfigurationDict]
    remove_network_access_configuration: NotRequired[bool]
    ip_address_type: NotRequired[str]
