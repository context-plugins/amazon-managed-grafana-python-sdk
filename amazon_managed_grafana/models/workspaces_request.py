from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_access_configuration import NetworkAccessConfiguration, NetworkAccessConfigurationDict
from .vpc_configuration import VpcConfiguration, VpcConfigurationDict


class WorkspacesRequest(SdkBaseModel):
    account_access_type: str = Field(alias="accountAccessType")
    """Specifies whether the workspace can access Amazon Web Services resources in this Amazon Web Services account
    only, or whether it can also access Amazon Web Services resources in other accounts in the same organization. If you
    specify ORGANIZATION, you must specify which organizational units the workspace can access in the
    workspaceOrganizationalUnits parameter."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive, user-provided identifier to ensure the idempotency of the request."""

    organization_role_name: Optional[str] = Field(default=UNSET, alias="organizationRoleName")
    """The name of an IAM role that already exists to use with Organizations to access Amazon Web Services data sources
    and notification channels in other accounts in an organization."""

    permission_type: str = Field(alias="permissionType")
    """When creating a workspace through the Amazon Web Services API, CLI or Amazon Web Services CloudFormation, you
    must manage IAM roles and provision the permissions that the workspace needs to use Amazon Web Services data sources
    and notification channels. You must also specify a workspaceRoleArn for a role that you will manage for the
    workspace to use when accessing those datasources and notification channels. The ability for Amazon Managed Grafana
    to create and update IAM roles on behalf of the user is supported only in the Amazon Managed Grafana console, where
    this value may be set to SERVICE_"""

    stack_set_name: Optional[str] = Field(default=UNSET, alias="stackSetName")
    """The name of the CloudFormation stack set to use to generate IAM roles to be used for this workspace."""

    workspace_data_sources: Optional[list[str]] = Field(default=UNSET, alias="workspaceDataSources")
    """This parameter is for internal use only, and should not be used."""

    workspace_description: Optional[str] = Field(default=UNSET, alias="workspaceDescription")
    r"""A description for the workspace. This is used only to help you identify this workspace. Pattern:
    ^[\\p{L}\\p{Z}\\p{N}\\p{P}]{0,2048}$"""

    workspace_name: Optional[str] = Field(default=UNSET, alias="workspaceName")
    """The name for the workspace. It does not have to be unique."""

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
    """Specified the IAM role that grants permissions to the Amazon Web Services resources that the workspace will view
    data from, including both data sources and notification channels. You are responsible for managing the permissions
    for this role as new data sources or notification channels are added."""

    authentication_providers: list[str] = Field(alias="authenticationProviders")
    """Specifies whether this workspace uses SAML 2.0, IAM Identity Center, or both to authenticate users for using the
    Grafana console within a workspace. For more information, see User authentication in Amazon Managed Grafana ."""

    tags: Optional[dict[str, str]] = UNSET
    """The list of tags associated with the workspace."""

    vpc_configuration: Optional[VpcConfiguration] = Field(default=UNSET, alias="vpcConfiguration")
    configuration: Optional[str] = UNSET
    """The configuration string for the workspace that you create. For more information about the format and
    configuration options available, see Working in your Grafana workspace."""

    network_access_control: Optional[NetworkAccessConfiguration] = Field(default=UNSET, alias="networkAccessControl")
    grafana_version: Optional[str] = Field(default=UNSET, alias="grafanaVersion")
    """Specifies the version of Grafana to support in the new workspace. If not specified, defaults to the latest
    version (for example, 10.4). To get a list of supported versions, use the ListVersions operation."""

    ip_address_type: Optional[str] = Field(default=UNSET, alias="ipAddressType")
    """Specifies whether the workspace supports IPv4 only, or IPv4 and IPv6. Valid values are IPv4 and DualStack. For
    more information about IP address types, see Network access control."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The ID or ARN of the Key Management Service key to use for encrypting workspace data."""


class WorkspacesRequestDict(TypedDict):
    account_access_type: str
    client_token: NotRequired[str]
    organization_role_name: NotRequired[str]
    permission_type: str
    stack_set_name: NotRequired[str]
    workspace_data_sources: NotRequired[list[str]]
    workspace_description: NotRequired[str]
    workspace_name: NotRequired[str]
    workspace_notification_destinations: NotRequired[list[str]]
    workspace_organizational_units: NotRequired[list[str]]
    workspace_role_arn: NotRequired[str]
    authentication_providers: list[str]
    tags: NotRequired[dict[str, str]]
    vpc_configuration: NotRequired[VpcConfigurationDict]
    configuration: NotRequired[str]
    network_access_control: NotRequired[NetworkAccessConfigurationDict]
    grafana_version: NotRequired[str]
    ip_address_type: NotRequired[str]
    kms_key_id: NotRequired[str]
