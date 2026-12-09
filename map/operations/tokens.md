<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tokens — operations

Accessor: `client.tokens` · Source: `amazon_managed_grafana/apis/tokens.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tokens.create_workspace_service_account_token

- **Route**: `POST /workspaces/{workspaceId}/serviceaccounts/{serviceAccountId}/tokens`
- **Auth**: `sigv4`
- **Signature**: `def create_workspace_service_account_token(service_account_id: str, workspace_id: str, *, body: WorkspacesServiceaccountsTokensRequest | WorkspacesServiceaccountsTokensRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `service_account_id`, `workspace_id`
- **Params**: `service_account_id` — path `serviceAccountId` · `workspace_id` — path `workspaceId` · `body` — JSON body
- **Returns (parsed)**: `CreateWorkspaceServiceAccountTokenResponse`
- **Returns (raw)**: `ApiResult[CreateWorkspaceServiceAccountTokenResponse, CreateWorkspaceServiceAccountTokenErrorBody]`
- **Error**: `CreateWorkspaceServiceAccountTokenErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesServiceaccountsTokensRequest` | `amazon_managed_grafana/models/workspaces_serviceaccounts_tokens_request.py` |
| `WorkspacesServiceaccountsTokensRequestDict` | `amazon_managed_grafana/models/workspaces_serviceaccounts_tokens_request.py` |
| `CreateWorkspaceServiceAccountTokenResponse` | `amazon_managed_grafana/models/create_workspace_service_account_token_response.py` |
| `CreateWorkspaceServiceAccountTokenErrorBody` | `amazon_managed_grafana/errors/create_workspace_service_account_token_error.py` |
| `ValidationException` | `amazon_managed_grafana/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_managed_grafana/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_managed_grafana/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_managed_grafana/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

### client.tokens.delete_workspace_service_account_token

- **Route**: `DELETE /workspaces/{workspaceId}/serviceaccounts/{serviceAccountId}/tokens/{tokenId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_workspace_service_account_token(token_id: str, service_account_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token_id`, `service_account_id`, `workspace_id`
- **Params**: `token_id` — path `tokenId` · `service_account_id` — path `serviceAccountId` · `workspace_id` — path `workspaceId`
- **Returns (parsed)**: `DeleteWorkspaceServiceAccountTokenResponse`
- **Returns (raw)**: `ApiResult[DeleteWorkspaceServiceAccountTokenResponse, DeleteWorkspaceServiceAccountTokenErrorBody]`
- **Error**: `DeleteWorkspaceServiceAccountTokenErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteWorkspaceServiceAccountTokenResponse` | `amazon_managed_grafana/models/delete_workspace_service_account_token_response.py` |
| `DeleteWorkspaceServiceAccountTokenErrorBody` | `amazon_managed_grafana/errors/delete_workspace_service_account_token_error.py` |
| `ValidationException` | `amazon_managed_grafana/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_managed_grafana/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_managed_grafana/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

### client.tokens.list_workspace_service_account_tokens

- **Route**: `GET /workspaces/{workspaceId}/serviceaccounts/{serviceAccountId}/tokens`
- **Auth**: `sigv4`
- **Signature**: `def list_workspace_service_account_tokens(service_account_id: str, workspace_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `service_account_id`, `workspace_id`
- **Params**: `service_account_id` — path `serviceAccountId` · `workspace_id` — path `workspaceId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListWorkspaceServiceAccountTokensResponse`
- **Returns (raw)**: `ApiResult[ListWorkspaceServiceAccountTokensResponse, ListWorkspaceServiceAccountTokensErrorBody]`
- **Error**: `ListWorkspaceServiceAccountTokensErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListWorkspaceServiceAccountTokensResponse` | `amazon_managed_grafana/models/list_workspace_service_account_tokens_response.py` |
| `ListWorkspaceServiceAccountTokensErrorBody` | `amazon_managed_grafana/errors/list_workspace_service_account_tokens_error.py` |
| `ValidationException` | `amazon_managed_grafana/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_managed_grafana/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_managed_grafana/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

