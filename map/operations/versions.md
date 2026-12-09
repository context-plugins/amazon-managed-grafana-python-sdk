<!-- Generated file — do not edit; regenerated with the SDK. -->

# Versions — operations

Accessor: `client.versions` · Source: `amazon_managed_grafana/apis/versions.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.versions.list_versions

- **Route**: `GET /versions`
- **Auth**: `sigv4`
- **Signature**: `def list_versions(*, max_results: int | None = None, next_token: str | None = None, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `workspace_id` — query `workspace-id`
- **Returns (parsed)**: `ListVersionsResponse`
- **Returns (raw)**: `ApiResult[ListVersionsResponse, ListVersionsErrorBody]`
- **Error**: `ListVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListVersionsResponse` | `amazon_managed_grafana/models/list_versions_response.py` |
| `ListVersionsErrorBody` | `amazon_managed_grafana/errors/list_versions_error.py` |
| `ValidationException` | `amazon_managed_grafana/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_managed_grafana/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_managed_grafana/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_managed_grafana/models/throttling_exception.py` |
| `InternalServerException` | `amazon_managed_grafana/models/internal_server_exception.py` |

