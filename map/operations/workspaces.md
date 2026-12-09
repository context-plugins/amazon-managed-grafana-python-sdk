<!-- Generated file — do not edit; regenerated with the SDK. -->

# Workspaces — operations

Accessor: `client.workspaces` · Source: `amazon_managed_grafana/apis/workspaces.py` · 15 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.workspaces.associate_license

- **Route**: `POST /workspaces/{workspaceId}/licenses/{licenseType}`
- **Auth**: `sigv4`
- **Signature**: `def associate_license(workspace_id: str, license_type: str, *, grafana_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`, `license_type`
- **Params**: `workspace_id` — path `workspaceId` · `license_type` — path `licenseType` · `grafana_token` — header `Grafana-Token`
- **Returns (parsed)**: `AssociateLicenseResponse`
- **Returns (raw)**: `ApiResult[AssociateLicenseResponse, AssociateLicenseErrorBody]`
- **Error**: `AssociateLicenseErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssociateLicenseResponse` | `amazon_managed_grafana/models/associate_license_response.py` |
| `AssociateLicenseErrorBody` | `amazon_managed_grafana/errors/associate_license_error.py` |
| `ValidationException` | `amazon_managed_grafana/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_managed_grafana/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

### client.workspaces.create_workspace

- **Route**: `POST /workspaces`
- **Auth**: `sigv4`
- **Signature**: `def create_workspace(*, body: WorkspacesRequest | WorkspacesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateWorkspaceResponse`
- **Returns (raw)**: `ApiResult[CreateWorkspaceResponse, CreateWorkspaceErrorBody]`
- **Error**: `CreateWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesRequest` | `amazon_managed_grafana/models/workspaces_request.py` |
| `WorkspacesRequestDict` | `amazon_managed_grafana/models/workspaces_request.py` |
| `CreateWorkspaceResponse` | `amazon_managed_grafana/models/create_workspace_response.py` |
| `CreateWorkspaceErrorBody` | `amazon_managed_grafana/errors/create_workspace_error.py` |
| `ValidationException` | `amazon_managed_grafana/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_managed_grafana/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ConflictException` | `amazon_managed_grafana/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

### client.workspaces.create_workspace_api_key

- **Route**: `POST /workspaces/{workspaceId}/apikeys`
- **Auth**: `sigv4`
- **Signature**: `def create_workspace_api_key(workspace_id: str, *, body: WorkspacesApikeysRequest | WorkspacesApikeysRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`
- **Params**: `workspace_id` — path `workspaceId` · `body` — JSON body
- **Returns (parsed)**: `CreateWorkspaceApiKeyResponse`
- **Returns (raw)**: `ApiResult[CreateWorkspaceApiKeyResponse, CreateWorkspaceApiKeyErrorBody]`
- **Error**: `CreateWorkspaceApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesApikeysRequest` | `amazon_managed_grafana/models/workspaces_apikeys_request.py` |
| `WorkspacesApikeysRequestDict` | `amazon_managed_grafana/models/workspaces_apikeys_request.py` |
| `CreateWorkspaceApiKeyResponse` | `amazon_managed_grafana/models/create_workspace_api_key_response.py` |
| `CreateWorkspaceApiKeyErrorBody` | `amazon_managed_grafana/errors/create_workspace_api_key_error.py` |
| `ValidationException` | `amazon_managed_grafana/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_managed_grafana/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_managed_grafana/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_managed_grafana/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

### client.workspaces.delete_workspace

- **Route**: `DELETE /workspaces/{workspaceId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_workspace(workspace_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`
- **Params**: `workspace_id` — path `workspaceId`
- **Returns (parsed)**: `DeleteWorkspaceResponse`
- **Returns (raw)**: `ApiResult[DeleteWorkspaceResponse, DeleteWorkspaceErrorBody]`
- **Error**: `DeleteWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteWorkspaceResponse` | `amazon_managed_grafana/models/delete_workspace_response.py` |
| `DeleteWorkspaceErrorBody` | `amazon_managed_grafana/errors/delete_workspace_error.py` |
| `ValidationException` | `amazon_managed_grafana/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_managed_grafana/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_managed_grafana/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

### client.workspaces.delete_workspace_api_key

- **Route**: `DELETE /workspaces/{workspaceId}/apikeys/{keyName}`
- **Auth**: `sigv4`
- **Signature**: `def delete_workspace_api_key(key_name: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `key_name`, `workspace_id`
- **Params**: `key_name` — path `keyName` · `workspace_id` — path `workspaceId`
- **Returns (parsed)**: `DeleteWorkspaceApiKeyResponse`
- **Returns (raw)**: `ApiResult[DeleteWorkspaceApiKeyResponse, DeleteWorkspaceApiKeyErrorBody]`
- **Error**: `DeleteWorkspaceApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteWorkspaceApiKeyResponse` | `amazon_managed_grafana/models/delete_workspace_api_key_response.py` |
| `DeleteWorkspaceApiKeyErrorBody` | `amazon_managed_grafana/errors/delete_workspace_api_key_error.py` |
| `ValidationException` | `amazon_managed_grafana/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_managed_grafana/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_managed_grafana/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

### client.workspaces.describe_workspace

- **Route**: `GET /workspaces/{workspaceId}`
- **Auth**: `sigv4`
- **Signature**: `def describe_workspace(workspace_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`
- **Params**: `workspace_id` — path `workspaceId`
- **Returns (parsed)**: `DescribeWorkspaceResponse`
- **Returns (raw)**: `ApiResult[DescribeWorkspaceResponse, DescribeWorkspaceErrorBody]`
- **Error**: `DescribeWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeWorkspaceResponse` | `amazon_managed_grafana/models/describe_workspace_response.py` |
| `DescribeWorkspaceErrorBody` | `amazon_managed_grafana/errors/describe_workspace_error.py` |
| `ValidationException` | `amazon_managed_grafana/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_managed_grafana/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

### client.workspaces.describe_workspace_authentication

- **Route**: `GET /workspaces/{workspaceId}/authentication`
- **Auth**: `sigv4`
- **Signature**: `def describe_workspace_authentication(workspace_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`
- **Params**: `workspace_id` — path `workspaceId`
- **Returns (parsed)**: `DescribeWorkspaceAuthenticationResponse`
- **Returns (raw)**: `ApiResult[DescribeWorkspaceAuthenticationResponse, DescribeWorkspaceAuthenticationErrorBody]`
- **Error**: `DescribeWorkspaceAuthenticationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeWorkspaceAuthenticationResponse` | `amazon_managed_grafana/models/describe_workspace_authentication_response.py` |
| `DescribeWorkspaceAuthenticationErrorBody` | `amazon_managed_grafana/errors/describe_workspace_authentication_error.py` |
| `ValidationException` | `amazon_managed_grafana/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_managed_grafana/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_managed_grafana/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

### client.workspaces.describe_workspace_configuration

- **Route**: `GET /workspaces/{workspaceId}/configuration`
- **Auth**: `sigv4`
- **Signature**: `def describe_workspace_configuration(workspace_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`
- **Params**: `workspace_id` — path `workspaceId`
- **Returns (parsed)**: `DescribeWorkspaceConfigurationResponse`
- **Returns (raw)**: `ApiResult[DescribeWorkspaceConfigurationResponse, DescribeWorkspaceConfigurationErrorBody]`
- **Error**: `DescribeWorkspaceConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeWorkspaceConfigurationResponse` | `amazon_managed_grafana/models/describe_workspace_configuration_response.py` |
| `DescribeWorkspaceConfigurationErrorBody` | `amazon_managed_grafana/errors/describe_workspace_configuration_error.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_managed_grafana/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

### client.workspaces.disassociate_license

- **Route**: `DELETE /workspaces/{workspaceId}/licenses/{licenseType}`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_license(workspace_id: str, license_type: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`, `license_type`
- **Params**: `workspace_id` — path `workspaceId` · `license_type` — path `licenseType`
- **Returns (parsed)**: `DisassociateLicenseResponse`
- **Returns (raw)**: `ApiResult[DisassociateLicenseResponse, DisassociateLicenseErrorBody]`
- **Error**: `DisassociateLicenseErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateLicenseResponse` | `amazon_managed_grafana/models/disassociate_license_response.py` |
| `DisassociateLicenseErrorBody` | `amazon_managed_grafana/errors/disassociate_license_error.py` |
| `ValidationException` | `amazon_managed_grafana/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_managed_grafana/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

### client.workspaces.list_permissions

- **Route**: `GET /workspaces/{workspaceId}/permissions`
- **Auth**: `sigv4`
- **Signature**: `def list_permissions(workspace_id: str, *, max_results: int | None = None, next_token: str | None = None, user_type: str | None = None, user_id: str | None = None, group_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`
- **Params**: `workspace_id` — path `workspaceId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `user_type` — query `userType` · `user_id` — query `userId` · `group_id` — query `groupId`
- **Returns (parsed)**: `ListPermissionsResponse`
- **Returns (raw)**: `ApiResult[ListPermissionsResponse, ListPermissionsErrorBody]`
- **Error**: `ListPermissionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPermissionsResponse` | `amazon_managed_grafana/models/list_permissions_response.py` |
| `ListPermissionsErrorBody` | `amazon_managed_grafana/errors/list_permissions_error.py` |
| `ValidationException` | `amazon_managed_grafana/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_managed_grafana/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

### client.workspaces.list_workspaces

- **Route**: `GET /workspaces`
- **Auth**: `sigv4`
- **Signature**: `def list_workspaces(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListWorkspacesResponse`
- **Returns (raw)**: `ApiResult[ListWorkspacesResponse, ListWorkspacesErrorBody]`
- **Error**: `ListWorkspacesErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListWorkspacesResponse` | `amazon_managed_grafana/models/list_workspaces_response.py` |
| `ListWorkspacesErrorBody` | `amazon_managed_grafana/errors/list_workspaces_error.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

### client.workspaces.update_permissions

- **Route**: `PATCH /workspaces/{workspaceId}/permissions`
- **Auth**: `sigv4`
- **Signature**: `def update_permissions(workspace_id: str, *, body: WorkspacesPermissionsRequest | WorkspacesPermissionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`
- **Params**: `workspace_id` — path `workspaceId` · `body` — JSON body
- **Returns (parsed)**: `UpdatePermissionsResponse`
- **Returns (raw)**: `ApiResult[UpdatePermissionsResponse, UpdatePermissionsErrorBody]`
- **Error**: `UpdatePermissionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesPermissionsRequest` | `amazon_managed_grafana/models/workspaces_permissions_request.py` |
| `WorkspacesPermissionsRequestDict` | `amazon_managed_grafana/models/workspaces_permissions_request.py` |
| `UpdatePermissionsResponse` | `amazon_managed_grafana/models/update_permissions_response.py` |
| `UpdatePermissionsErrorBody` | `amazon_managed_grafana/errors/update_permissions_error.py` |
| `ValidationException` | `amazon_managed_grafana/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_managed_grafana/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

### client.workspaces.update_workspace

- **Route**: `PUT /workspaces/{workspaceId}`
- **Auth**: `sigv4`
- **Signature**: `def update_workspace(workspace_id: str, *, body: WorkspacesRequestUpdateWorkspace | WorkspacesRequestUpdateWorkspaceDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`
- **Params**: `workspace_id` — path `workspaceId` · `body` — JSON body
- **Returns (parsed)**: `UpdateWorkspaceResponse`
- **Returns (raw)**: `ApiResult[UpdateWorkspaceResponse, UpdateWorkspaceErrorBody]`
- **Error**: `UpdateWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesRequestUpdateWorkspace` | `amazon_managed_grafana/models/workspaces_request_update_workspace.py` |
| `WorkspacesRequestUpdateWorkspaceDict` | `amazon_managed_grafana/models/workspaces_request_update_workspace.py` |
| `UpdateWorkspaceResponse` | `amazon_managed_grafana/models/update_workspace_response.py` |
| `UpdateWorkspaceErrorBody` | `amazon_managed_grafana/errors/update_workspace_error.py` |
| `ValidationException` | `amazon_managed_grafana/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_managed_grafana/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_managed_grafana/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

### client.workspaces.update_workspace_authentication

- **Route**: `POST /workspaces/{workspaceId}/authentication`
- **Auth**: `sigv4`
- **Signature**: `def update_workspace_authentication(workspace_id: str, *, body: WorkspacesAuthenticationRequest | WorkspacesAuthenticationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`
- **Params**: `workspace_id` — path `workspaceId` · `body` — JSON body
- **Returns (parsed)**: `UpdateWorkspaceAuthenticationResponse`
- **Returns (raw)**: `ApiResult[UpdateWorkspaceAuthenticationResponse, UpdateWorkspaceAuthenticationErrorBody]`
- **Error**: `UpdateWorkspaceAuthenticationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesAuthenticationRequest` | `amazon_managed_grafana/models/workspaces_authentication_request.py` |
| `WorkspacesAuthenticationRequestDict` | `amazon_managed_grafana/models/workspaces_authentication_request.py` |
| `UpdateWorkspaceAuthenticationResponse` | `amazon_managed_grafana/models/update_workspace_authentication_response.py` |
| `UpdateWorkspaceAuthenticationErrorBody` | `amazon_managed_grafana/errors/update_workspace_authentication_error.py` |
| `ValidationException` | `amazon_managed_grafana/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_managed_grafana/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_managed_grafana/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

### client.workspaces.update_workspace_configuration

- **Route**: `PUT /workspaces/{workspaceId}/configuration`
- **Auth**: `sigv4`
- **Signature**: `def update_workspace_configuration(workspace_id: str, *, body: WorkspacesConfigurationRequest | WorkspacesConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`
- **Params**: `workspace_id` — path `workspaceId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateWorkspaceConfigurationErrorBody]`
- **Error**: `UpdateWorkspaceConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesConfigurationRequest` | `amazon_managed_grafana/models/workspaces_configuration_request.py` |
| `WorkspacesConfigurationRequestDict` | `amazon_managed_grafana/models/workspaces_configuration_request.py` |
| `UpdateWorkspaceConfigurationErrorBody` | `amazon_managed_grafana/errors/update_workspace_configuration_error.py` |
| `ValidationException` | `amazon_managed_grafana/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_managed_grafana/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_managed_grafana/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

