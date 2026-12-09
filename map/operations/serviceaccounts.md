<!-- Generated file — do not edit; regenerated with the SDK. -->

# Serviceaccounts — operations

Accessor: `client.serviceaccounts` · Source: `amazon_managed_grafana/apis/serviceaccounts.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.serviceaccounts.create_workspace_service_account

- **Route**: `POST /workspaces/{workspaceId}/serviceaccounts`
- **Auth**: `sigv4`
- **Signature**: `def create_workspace_service_account(workspace_id: str, *, body: WorkspacesServiceaccountsRequest | WorkspacesServiceaccountsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`
- **Params**: `workspace_id` — path `workspaceId` · `body` — JSON body
- **Returns (parsed)**: `CreateWorkspaceServiceAccountResponse`
- **Returns (raw)**: `ApiResult[CreateWorkspaceServiceAccountResponse, CreateWorkspaceServiceAccountErrorBody]`
- **Error**: `CreateWorkspaceServiceAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesServiceaccountsRequest` | `amazon_managed_grafana/models/workspaces_serviceaccounts_request.py` |
| `WorkspacesServiceaccountsRequestDict` | `amazon_managed_grafana/models/workspaces_serviceaccounts_request.py` |
| `CreateWorkspaceServiceAccountResponse` | `amazon_managed_grafana/models/create_workspace_service_account_response.py` |
| `CreateWorkspaceServiceAccountErrorBody` | `amazon_managed_grafana/errors/create_workspace_service_account_error.py` |
| `ValidationException` | `amazon_managed_grafana/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_managed_grafana/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_managed_grafana/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_managed_grafana/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

### client.serviceaccounts.delete_workspace_service_account

- **Route**: `DELETE /workspaces/{workspaceId}/serviceaccounts/{serviceAccountId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_workspace_service_account(service_account_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `service_account_id`, `workspace_id`
- **Params**: `service_account_id` — path `serviceAccountId` · `workspace_id` — path `workspaceId`
- **Returns (parsed)**: `DeleteWorkspaceServiceAccountResponse`
- **Returns (raw)**: `ApiResult[DeleteWorkspaceServiceAccountResponse, DeleteWorkspaceServiceAccountErrorBody]`
- **Error**: `DeleteWorkspaceServiceAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteWorkspaceServiceAccountResponse` | `amazon_managed_grafana/models/delete_workspace_service_account_response.py` |
| `DeleteWorkspaceServiceAccountErrorBody` | `amazon_managed_grafana/errors/delete_workspace_service_account_error.py` |
| `ValidationException` | `amazon_managed_grafana/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_managed_grafana/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_managed_grafana/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

### client.serviceaccounts.list_workspace_service_accounts

- **Route**: `GET /workspaces/{workspaceId}/serviceaccounts`
- **Auth**: `sigv4`
- **Signature**: `def list_workspace_service_accounts(workspace_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`
- **Params**: `workspace_id` — path `workspaceId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListWorkspaceServiceAccountsResponse`
- **Returns (raw)**: `ApiResult[ListWorkspaceServiceAccountsResponse, ListWorkspaceServiceAccountsErrorBody]`
- **Error**: `ListWorkspaceServiceAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListWorkspaceServiceAccountsResponse` | `amazon_managed_grafana/models/list_workspace_service_accounts_response.py` |
| `ListWorkspaceServiceAccountsErrorBody` | `amazon_managed_grafana/errors/list_workspace_service_accounts_error.py` |
| `ValidationException` | `amazon_managed_grafana/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_managed_grafana/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_managed_grafana/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

