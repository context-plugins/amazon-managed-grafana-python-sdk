from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_summary import AuthenticationSummary, AuthenticationSummaryDict
from .network_access_configuration import NetworkAccessConfiguration, NetworkAccessConfigurationDict
from .vpc_configuration import VpcConfiguration, VpcConfigurationDict


class WorkspaceDescription(SdkBaseModel):
    account_access_type: Optional[str] = Field(default=UNSET, alias="accountAccessType")
    """Specifies whether the workspace can access Amazon Web Services resources in this Amazon Web Services account
    only, or whether it can also access Amazon Web Services resources in other accounts in the same organization. If
    this is ORGANIZATION, the workspaceOrganizationalUnits parameter specifies which organizational units the workspace
    can access."""

    created: str
    """The date that the workspace was created."""

    data_sources: list[str] = Field(alias="dataSources")
    """Specifies the Amazon Web Services data sources that have been configured to have IAM roles and permissions
    created to allow Amazon Managed Grafana to read data from these sources. This list is only used when the workspace
    was created through the Amazon Web Services console, and the permissionType is SERVICE_MANAGED."""

    description: Optional[str] = UNSET
    """The user-defined description of the workspace."""

    endpoint: str
    """The URL that users can use to access the Grafana console in the workspace."""

    grafana_version: str = Field(alias="grafanaVersion")
    """The version of Grafana supported in this workspace."""

    id: str
    """The unique ID of this workspace."""

    modified: str
    """The most recent date that the workspace was modified."""

    name: Optional[str] = UNSET
    """The name of the workspace."""

    organization_role_name: Optional[str] = Field(default=UNSET, alias="organizationRoleName")
    """The name of the IAM role that is used to access resources through Organizations."""

    notification_destinations: Optional[list[str]] = Field(default=UNSET, alias="notificationDestinations")
    """The Amazon Web Services notification channels that Amazon Managed Grafana can automatically create IAM roles and
    permissions for, to allow Amazon Managed Grafana to use these channels."""

    organizational_units: Optional[list[str]] = Field(default=UNSET, alias="organizationalUnits")
    """Specifies the organizational units that this workspace is allowed to use data sources from, if this workspace is
    in an account that is part of an organization."""

    permission_type: Optional[str] = Field(default=UNSET, alias="permissionType")
    """If this is SERVICE_MANAGED, and the workplace was created through the Amazon Managed Grafana console, then Amazon
    Managed Grafana automatically creates the IAM roles and provisions the permissions that the workspace needs to use
    Amazon Web Services data sources and notification channels. If this is CUSTOMER_MANAGED, you must manage those roles
    and permissions yourself. If you are working with a workspace in a member account of an organization and that
    account is not a delegated administrator account, and you want the workspace to access data sources in other Amazon
    Web Services accounts in the"""

    stack_set_name: Optional[str] = Field(default=UNSET, alias="stackSetName")
    """The name of the CloudFormation stack set that is used to generate IAM roles to be used for this workspace."""

    status: str
    """The current status of the workspace."""

    workspace_role_arn: Optional[str] = Field(default=UNSET, alias="workspaceRoleArn")
    """The IAM role that grants permissions to the Amazon Web Services resources that the workspace will view data from.
    This role must already exist."""

    license_type: Optional[str] = Field(default=UNSET, alias="licenseType")
    """Specifies whether this workspace has a full Grafana Enterprise license. Amazon Managed Grafana workspaces no
    longer support Grafana Enterprise free trials."""

    free_trial_consumed: Optional[bool] = Field(default=UNSET, alias="freeTrialConsumed")
    """Specifies whether this workspace has already fully used its free trial for Grafana Enterprise. Amazon Managed
    Grafana workspaces no longer support Grafana Enterprise free trials."""

    license_expiration: Optional[str] = Field(default=UNSET, alias="licenseExpiration")
    """If this workspace has a full Grafana Enterprise license purchased through Amazon Web Services Marketplace, this
    specifies when the license ends and will need to be renewed. Purchasing the Enterprise plugins option through Amazon
    Managed Grafana does not have an expiration. It is valid until the license is removed."""

    free_trial_expiration: Optional[str] = Field(default=UNSET, alias="freeTrialExpiration")
    """If this workspace is currently in the free trial period for Grafana Enterprise, this value specifies when that
    free trial ends. Amazon Managed Grafana workspaces no longer support Grafana Enterprise free trials."""

    authentication: AuthenticationSummary
    tags: Optional[dict[str, str]] = UNSET
    """The list of tags associated with the workspace."""

    vpc_configuration: Optional[VpcConfiguration] = Field(default=UNSET, alias="vpcConfiguration")
    network_access_control: Optional[NetworkAccessConfiguration] = Field(default=UNSET, alias="networkAccessControl")
    grafana_token: Optional[str] = Field(default=UNSET, alias="grafanaToken")
    """The token that ties this workspace to a Grafana Labs account. For more information, see Link your account with
    Grafana Labs."""

    ip_address_type: Optional[str] = Field(default=UNSET, alias="ipAddressType")
    """The type of IP addresses supported for connection to the workspace. Valid values are IPv4 and DualStack."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The ID or ARN of the Key Management Service key used for encrypting workspace data."""

    degraded_workspace_reason: Optional[str] = Field(default=UNSET, alias="degradedWorkspaceReason")
    """If the workspace is in the DEGRADED status, this field describes the reason the workspace is degraded."""


class WorkspaceDescriptionDict(TypedDict):
    account_access_type: NotRequired[str]
    created: str
    data_sources: list[str]
    description: NotRequired[str]
    endpoint: str
    grafana_version: str
    id: str
    modified: str
    name: NotRequired[str]
    organization_role_name: NotRequired[str]
    notification_destinations: NotRequired[list[str]]
    organizational_units: NotRequired[list[str]]
    permission_type: NotRequired[str]
    stack_set_name: NotRequired[str]
    status: str
    workspace_role_arn: NotRequired[str]
    license_type: NotRequired[str]
    free_trial_consumed: NotRequired[bool]
    license_expiration: NotRequired[str]
    free_trial_expiration: NotRequired[str]
    authentication: AuthenticationSummaryDict
    tags: NotRequired[dict[str, str]]
    vpc_configuration: NotRequired[VpcConfigurationDict]
    network_access_control: NotRequired[NetworkAccessConfigurationDict]
    grafana_token: NotRequired[str]
    ip_address_type: NotRequired[str]
    kms_key_id: NotRequired[str]
    degraded_workspace_reason: NotRequired[str]
