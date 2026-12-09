from .access_denied_exception import AccessDeniedException, AccessDeniedExceptionDict
from .access_denied_exception_error import AccessDeniedExceptionError, AccessDeniedExceptionErrorDict
from .assertion_attributes import AssertionAttributes, AssertionAttributesDict
from .associate_license_response import AssociateLicenseResponse, AssociateLicenseResponseDict
from .authentication_description import AuthenticationDescription, AuthenticationDescriptionDict
from .authentication_summary import AuthenticationSummary, AuthenticationSummaryDict
from .aws_sso_authentication import AwsSsoAuthentication, AwsSsoAuthenticationDict
from .conflict_exception import ConflictException, ConflictExceptionDict
from .conflict_exception_error import ConflictExceptionError, ConflictExceptionErrorDict
from .create_workspace_api_key_response import CreateWorkspaceApiKeyResponse, CreateWorkspaceApiKeyResponseDict
from .create_workspace_response import CreateWorkspaceResponse, CreateWorkspaceResponseDict
from .create_workspace_service_account_response import (
    CreateWorkspaceServiceAccountResponse,
    CreateWorkspaceServiceAccountResponseDict,
)
from .create_workspace_service_account_token_response import (
    CreateWorkspaceServiceAccountTokenResponse,
    CreateWorkspaceServiceAccountTokenResponseDict,
)
from .delete_workspace_api_key_response import DeleteWorkspaceApiKeyResponse, DeleteWorkspaceApiKeyResponseDict
from .delete_workspace_response import DeleteWorkspaceResponse, DeleteWorkspaceResponseDict
from .delete_workspace_service_account_response import (
    DeleteWorkspaceServiceAccountResponse,
    DeleteWorkspaceServiceAccountResponseDict,
)
from .delete_workspace_service_account_token_response import (
    DeleteWorkspaceServiceAccountTokenResponse,
    DeleteWorkspaceServiceAccountTokenResponseDict,
)
from .describe_workspace_authentication_response import (
    DescribeWorkspaceAuthenticationResponse,
    DescribeWorkspaceAuthenticationResponseDict,
)
from .describe_workspace_configuration_response import (
    DescribeWorkspaceConfigurationResponse,
    DescribeWorkspaceConfigurationResponseDict,
)
from .describe_workspace_response import DescribeWorkspaceResponse, DescribeWorkspaceResponseDict
from .disassociate_license_response import DisassociateLicenseResponse, DisassociateLicenseResponseDict
from .idp_metadata import IdpMetadata, IdpMetadataDict
from .internal_server_exception import InternalServerException, InternalServerExceptionDict
from .internal_server_exception_error import InternalServerExceptionError, InternalServerExceptionErrorDict
from .list_permissions_response import ListPermissionsResponse, ListPermissionsResponseDict
from .list_tags_for_resource_response import ListTagsForResourceResponse, ListTagsForResourceResponseDict
from .list_versions_response import ListVersionsResponse, ListVersionsResponseDict
from .list_workspace_service_account_tokens_response import (
    ListWorkspaceServiceAccountTokensResponse,
    ListWorkspaceServiceAccountTokensResponseDict,
)
from .list_workspace_service_accounts_response import (
    ListWorkspaceServiceAccountsResponse,
    ListWorkspaceServiceAccountsResponseDict,
)
from .list_workspaces_response import ListWorkspacesResponse, ListWorkspacesResponseDict
from .network_access_configuration import NetworkAccessConfiguration, NetworkAccessConfigurationDict
from .permission_entry import PermissionEntry, PermissionEntryDict
from .resource_not_found_exception import ResourceNotFoundException, ResourceNotFoundExceptionDict
from .resource_not_found_exception_error import ResourceNotFoundExceptionError, ResourceNotFoundExceptionErrorDict
from .role_values import RoleValues, RoleValuesDict
from .saml_authentication import SamlAuthentication, SamlAuthenticationDict
from .saml_configuration import SamlConfiguration, SamlConfigurationDict
from .service_account_summary import ServiceAccountSummary, ServiceAccountSummaryDict
from .service_account_token_summary import ServiceAccountTokenSummary, ServiceAccountTokenSummaryDict
from .service_account_token_summary_with_key import (
    ServiceAccountTokenSummaryWithKey,
    ServiceAccountTokenSummaryWithKeyDict,
)
from .service_quota_exceeded_exception import ServiceQuotaExceededException, ServiceQuotaExceededExceptionDict
from .service_quota_exceeded_exception_error import (
    ServiceQuotaExceededExceptionError,
    ServiceQuotaExceededExceptionErrorDict,
)
from .tags_request import TagsRequest, TagsRequestDict
from .throttling_exception import ThrottlingException, ThrottlingExceptionDict
from .throttling_exception_error import ThrottlingExceptionError, ThrottlingExceptionErrorDict
from .update_error import UpdateError, UpdateErrorDict
from .update_instruction import UpdateInstruction, UpdateInstructionDict
from .update_permissions_response import UpdatePermissionsResponse, UpdatePermissionsResponseDict
from .update_workspace_authentication_response import (
    UpdateWorkspaceAuthenticationResponse,
    UpdateWorkspaceAuthenticationResponseDict,
)
from .update_workspace_response import UpdateWorkspaceResponse, UpdateWorkspaceResponseDict
from .user import User, UserDict
from .validation_exception import ValidationException, ValidationExceptionDict
from .validation_exception_error import ValidationExceptionError, ValidationExceptionErrorDict
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict
from .vpc_configuration import VpcConfiguration, VpcConfigurationDict
from .workspace_description import WorkspaceDescription, WorkspaceDescriptionDict
from .workspace_summary import WorkspaceSummary, WorkspaceSummaryDict
from .workspaces_apikeys_request import WorkspacesApikeysRequest, WorkspacesApikeysRequestDict
from .workspaces_authentication_request import WorkspacesAuthenticationRequest, WorkspacesAuthenticationRequestDict
from .workspaces_configuration_request import WorkspacesConfigurationRequest, WorkspacesConfigurationRequestDict
from .workspaces_permissions_request import WorkspacesPermissionsRequest, WorkspacesPermissionsRequestDict
from .workspaces_request import WorkspacesRequest, WorkspacesRequestDict
from .workspaces_request_update_workspace import WorkspacesRequestUpdateWorkspace, WorkspacesRequestUpdateWorkspaceDict
from .workspaces_serviceaccounts_request import WorkspacesServiceaccountsRequest, WorkspacesServiceaccountsRequestDict
from .workspaces_serviceaccounts_tokens_request import (
    WorkspacesServiceaccountsTokensRequest,
    WorkspacesServiceaccountsTokensRequestDict,
)

__all__ = [
    "AccessDeniedException",
    "AccessDeniedExceptionDict",
    "AccessDeniedExceptionError",
    "AccessDeniedExceptionErrorDict",
    "AssertionAttributes",
    "AssertionAttributesDict",
    "AssociateLicenseResponse",
    "AssociateLicenseResponseDict",
    "AuthenticationDescription",
    "AuthenticationDescriptionDict",
    "AuthenticationSummary",
    "AuthenticationSummaryDict",
    "AwsSsoAuthentication",
    "AwsSsoAuthenticationDict",
    "ConflictException",
    "ConflictExceptionDict",
    "ConflictExceptionError",
    "ConflictExceptionErrorDict",
    "CreateWorkspaceApiKeyResponse",
    "CreateWorkspaceApiKeyResponseDict",
    "CreateWorkspaceResponse",
    "CreateWorkspaceResponseDict",
    "CreateWorkspaceServiceAccountResponse",
    "CreateWorkspaceServiceAccountResponseDict",
    "CreateWorkspaceServiceAccountTokenResponse",
    "CreateWorkspaceServiceAccountTokenResponseDict",
    "DeleteWorkspaceApiKeyResponse",
    "DeleteWorkspaceApiKeyResponseDict",
    "DeleteWorkspaceResponse",
    "DeleteWorkspaceResponseDict",
    "DeleteWorkspaceServiceAccountResponse",
    "DeleteWorkspaceServiceAccountResponseDict",
    "DeleteWorkspaceServiceAccountTokenResponse",
    "DeleteWorkspaceServiceAccountTokenResponseDict",
    "DescribeWorkspaceAuthenticationResponse",
    "DescribeWorkspaceAuthenticationResponseDict",
    "DescribeWorkspaceConfigurationResponse",
    "DescribeWorkspaceConfigurationResponseDict",
    "DescribeWorkspaceResponse",
    "DescribeWorkspaceResponseDict",
    "DisassociateLicenseResponse",
    "DisassociateLicenseResponseDict",
    "IdpMetadata",
    "IdpMetadataDict",
    "InternalServerException",
    "InternalServerExceptionDict",
    "InternalServerExceptionError",
    "InternalServerExceptionErrorDict",
    "ListPermissionsResponse",
    "ListPermissionsResponseDict",
    "ListTagsForResourceResponse",
    "ListTagsForResourceResponseDict",
    "ListVersionsResponse",
    "ListVersionsResponseDict",
    "ListWorkspaceServiceAccountTokensResponse",
    "ListWorkspaceServiceAccountTokensResponseDict",
    "ListWorkspaceServiceAccountsResponse",
    "ListWorkspaceServiceAccountsResponseDict",
    "ListWorkspacesResponse",
    "ListWorkspacesResponseDict",
    "NetworkAccessConfiguration",
    "NetworkAccessConfigurationDict",
    "PermissionEntry",
    "PermissionEntryDict",
    "ResourceNotFoundException",
    "ResourceNotFoundExceptionDict",
    "ResourceNotFoundExceptionError",
    "ResourceNotFoundExceptionErrorDict",
    "RoleValues",
    "RoleValuesDict",
    "SamlAuthentication",
    "SamlAuthenticationDict",
    "SamlConfiguration",
    "SamlConfigurationDict",
    "ServiceAccountSummary",
    "ServiceAccountSummaryDict",
    "ServiceAccountTokenSummary",
    "ServiceAccountTokenSummaryDict",
    "ServiceAccountTokenSummaryWithKey",
    "ServiceAccountTokenSummaryWithKeyDict",
    "ServiceQuotaExceededException",
    "ServiceQuotaExceededExceptionDict",
    "ServiceQuotaExceededExceptionError",
    "ServiceQuotaExceededExceptionErrorDict",
    "TagsRequest",
    "TagsRequestDict",
    "ThrottlingException",
    "ThrottlingExceptionDict",
    "ThrottlingExceptionError",
    "ThrottlingExceptionErrorDict",
    "UpdateError",
    "UpdateErrorDict",
    "UpdateInstruction",
    "UpdateInstructionDict",
    "UpdatePermissionsResponse",
    "UpdatePermissionsResponseDict",
    "UpdateWorkspaceAuthenticationResponse",
    "UpdateWorkspaceAuthenticationResponseDict",
    "UpdateWorkspaceResponse",
    "UpdateWorkspaceResponseDict",
    "User",
    "UserDict",
    "ValidationException",
    "ValidationExceptionDict",
    "ValidationExceptionError",
    "ValidationExceptionErrorDict",
    "ValidationExceptionField",
    "ValidationExceptionFieldDict",
    "VpcConfiguration",
    "VpcConfigurationDict",
    "WorkspaceDescription",
    "WorkspaceDescriptionDict",
    "WorkspaceSummary",
    "WorkspaceSummaryDict",
    "WorkspacesApikeysRequest",
    "WorkspacesApikeysRequestDict",
    "WorkspacesAuthenticationRequest",
    "WorkspacesAuthenticationRequestDict",
    "WorkspacesConfigurationRequest",
    "WorkspacesConfigurationRequestDict",
    "WorkspacesPermissionsRequest",
    "WorkspacesPermissionsRequestDict",
    "WorkspacesRequest",
    "WorkspacesRequestDict",
    "WorkspacesRequestUpdateWorkspace",
    "WorkspacesRequestUpdateWorkspaceDict",
    "WorkspacesServiceaccountsRequest",
    "WorkspacesServiceaccountsRequestDict",
    "WorkspacesServiceaccountsTokensRequest",
    "WorkspacesServiceaccountsTokensRequestDict",
]
