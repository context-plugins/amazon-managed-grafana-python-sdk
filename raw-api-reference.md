# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonManagedGrafanaClient](amazon_managed_grafana/client.py)

## Serviceaccounts

> Source: [Serviceaccounts](amazon_managed_grafana/apis/serviceaccounts.py)

<details>
<summary><code>def create_workspace_service_account(workspace_id: str, *, body: WorkspacesServiceaccountsRequest | WorkspacesServiceaccountsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateWorkspaceServiceAccountResponse, CreateWorkspaceServiceAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a service account for the workspace. A service account can be used to call Grafana HTTP APIs, and run automated workloads. After creating the service account with the correct GrafanaRole for your use case, use CreateWorkspaceServiceAccountToken to create a token that can be used to authenticate and authorize Grafana HTTP API calls. You can only create service accounts for workspaces that are compatible with Grafana version 9 and above. For more information about service accounts, see Service accounts in the Amazon Managed Grafana User Guide. For more information about the Grafana HTTP APIs, see Using Grafana HTTP APIs in the Amazon Managed Grafana User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.serviceaccounts.with_raw_response.create_workspace_service_account("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateWorkspaceServiceAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWorkspaceServiceAccountErrorBody
```

**Async**

```python
result = await async_client.serviceaccounts.with_raw_response.create_workspace_service_account("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateWorkspaceServiceAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWorkspaceServiceAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workspace_id</code> | <code>str</code> | The ID of the workspace within which to create the service account. |
| <code>body</code> | <code>[WorkspacesServiceaccountsRequest](amazon_managed_grafana/models/workspaces_serviceaccounts_request.py) \| [WorkspacesServiceaccountsRequestDict](amazon_managed_grafana/models/workspaces_serviceaccounts_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[CreateWorkspaceServiceAccountResponse](amazon_managed_grafana/models/create_workspace_service_account_response.py), [CreateWorkspaceServiceAccountErrorBody](amazon_managed_grafana/errors/create_workspace_service_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateWorkspaceServiceAccountResponse](amazon_managed_grafana/models/create_workspace_service_account_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateWorkspaceServiceAccountErrorBody](amazon_managed_grafana/errors/create_workspace_service_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_managed_grafana/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_managed_grafana/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_workspace_service_account(service_account_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteWorkspaceServiceAccountResponse, DeleteWorkspaceServiceAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a workspace service account from the workspace. This will delete any tokens created for the service account, as well. If the tokens are currently in use, the will fail to authenticate / authorize after they are deleted. Service accounts are only available for workspaces that are compatible with Grafana version 9 and above.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.serviceaccounts.with_raw_response.delete_workspace_service_account(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteWorkspaceServiceAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWorkspaceServiceAccountErrorBody
```

**Async**

```python
result = await async_client.serviceaccounts.with_raw_response.delete_workspace_service_account(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteWorkspaceServiceAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWorkspaceServiceAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>service_account_id</code> | <code>str</code> | The ID of the service account to delete. |
| <code>workspace_id</code> | <code>str</code> | The ID of the workspace where the service account resides. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[DeleteWorkspaceServiceAccountResponse](amazon_managed_grafana/models/delete_workspace_service_account_response.py), [DeleteWorkspaceServiceAccountErrorBody](amazon_managed_grafana/errors/delete_workspace_service_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteWorkspaceServiceAccountResponse](amazon_managed_grafana/models/delete_workspace_service_account_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteWorkspaceServiceAccountErrorBody](amazon_managed_grafana/errors/delete_workspace_service_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_managed_grafana/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_workspace_service_accounts(workspace_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListWorkspaceServiceAccountsResponse, ListWorkspaceServiceAccountsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of service accounts for a workspace. Service accounts are only available for workspaces that are compatible with Grafana version 9 and above.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.serviceaccounts.with_raw_response.list_workspace_service_accounts("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkspaceServiceAccountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkspaceServiceAccountsErrorBody
```

**Async**

```python
result = await async_client.serviceaccounts.with_raw_response.list_workspace_service_accounts("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkspaceServiceAccountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkspaceServiceAccountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workspace_id</code> | <code>str</code> | The workspace for which to list service accounts. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of service accounts to include in the results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of service accounts to return. (You receive this token from a previous ListWorkspaceServiceAccounts operation.)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[ListWorkspaceServiceAccountsResponse](amazon_managed_grafana/models/list_workspace_service_accounts_response.py), [ListWorkspaceServiceAccountsErrorBody](amazon_managed_grafana/errors/list_workspace_service_accounts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListWorkspaceServiceAccountsResponse](amazon_managed_grafana/models/list_workspace_service_accounts_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListWorkspaceServiceAccountsErrorBody](amazon_managed_grafana/errors/list_workspace_service_accounts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_managed_grafana/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_managed_grafana/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The ListTagsForResource operation returns the tags that are associated with the Amazon Managed Service for Grafana resource specified by the resourceArn. Currently, the only resource that can be tagged is a workspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource the list of tags are associated with. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[ListTagsForResourceResponse](amazon_managed_grafana/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_managed_grafana/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_managed_grafana/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_managed_grafana/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The TagResource operation associates tags with an Amazon Managed Grafana resource. Currently, the only resource that can be tagged is workspaces. If you specify a new tag key for the resource, this tag is appended to the list of tags associated with the resource. If you specify a tag key that is already associated with the resource, the new tag value that you specify replaces the previous value for that tag.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource the tag is associated with. |
| <code>body</code> | <code>[TagsRequest](amazon_managed_grafana/models/tags_request.py) \| [TagsRequestDict](amazon_managed_grafana/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_managed_grafana/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_managed_grafana/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The UntagResource operation removes the association of the tag with the Amazon Managed Grafana resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource the tag association is removed from. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The key values of the tag to be removed from the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_managed_grafana/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_managed_grafana/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tokens

> Source: [Tokens](amazon_managed_grafana/apis/tokens.py)

<details>
<summary><code>def create_workspace_service_account_token(service_account_id: str, workspace_id: str, *, body: WorkspacesServiceaccountsTokensRequest | WorkspacesServiceaccountsTokensRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateWorkspaceServiceAccountTokenResponse, CreateWorkspaceServiceAccountTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a token that can be used to authenticate and authorize Grafana HTTP API operations for the given workspace service account. The service account acts as a user for the API operations, and defines the permissions that are used by the API. When you create the service account token, you will receive a key that is used when calling Grafana APIs. Do not lose this key, as it will not be retrievable again. If you do lose the key, you can delete the token and recreate it to receive a new key. This will disable the initial key. Service accounts are only available for workspaces that are compatible with Grafana version 9 and above.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tokens.with_raw_response.create_workspace_service_account_token(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateWorkspaceServiceAccountTokenResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWorkspaceServiceAccountTokenErrorBody
```

**Async**

```python
result = await async_client.tokens.with_raw_response.create_workspace_service_account_token(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateWorkspaceServiceAccountTokenResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWorkspaceServiceAccountTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>service_account_id</code> | <code>str</code> | The ID of the service account for which to create a token. |
| <code>workspace_id</code> | <code>str</code> | The ID of the workspace the service account resides within. |
| <code>body</code> | <code>[WorkspacesServiceaccountsTokensRequest](amazon_managed_grafana/models/workspaces_serviceaccounts_tokens_request.py) \| [WorkspacesServiceaccountsTokensRequestDict](amazon_managed_grafana/models/workspaces_serviceaccounts_tokens_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[CreateWorkspaceServiceAccountTokenResponse](amazon_managed_grafana/models/create_workspace_service_account_token_response.py), [CreateWorkspaceServiceAccountTokenErrorBody](amazon_managed_grafana/errors/create_workspace_service_account_token_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateWorkspaceServiceAccountTokenResponse](amazon_managed_grafana/models/create_workspace_service_account_token_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateWorkspaceServiceAccountTokenErrorBody](amazon_managed_grafana/errors/create_workspace_service_account_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_managed_grafana/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_managed_grafana/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_workspace_service_account_token(token_id: str, service_account_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteWorkspaceServiceAccountTokenResponse, DeleteWorkspaceServiceAccountTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a token for the workspace service account. This will disable the key associated with the token. If any automation is currently using the key, it will no longer be authenticated or authorized to perform actions with the Grafana HTTP APIs. Service accounts are only available for workspaces that are compatible with Grafana version 9 and above.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tokens.with_raw_response.delete_workspace_service_account_token(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteWorkspaceServiceAccountTokenResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWorkspaceServiceAccountTokenErrorBody
```

**Async**

```python
result = await async_client.tokens.with_raw_response.delete_workspace_service_account_token(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteWorkspaceServiceAccountTokenResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWorkspaceServiceAccountTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token_id</code> | <code>str</code> | The ID of the token to delete. |
| <code>service_account_id</code> | <code>str</code> | The ID of the service account from which to delete the token. |
| <code>workspace_id</code> | <code>str</code> | The ID of the workspace from which to delete the token. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[DeleteWorkspaceServiceAccountTokenResponse](amazon_managed_grafana/models/delete_workspace_service_account_token_response.py), [DeleteWorkspaceServiceAccountTokenErrorBody](amazon_managed_grafana/errors/delete_workspace_service_account_token_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteWorkspaceServiceAccountTokenResponse](amazon_managed_grafana/models/delete_workspace_service_account_token_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteWorkspaceServiceAccountTokenErrorBody](amazon_managed_grafana/errors/delete_workspace_service_account_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_managed_grafana/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_workspace_service_account_tokens(service_account_id: str, workspace_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListWorkspaceServiceAccountTokensResponse, ListWorkspaceServiceAccountTokensErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of tokens for a workspace service account. This does not return the key for each token. You cannot access keys after they are created. To create a new key, delete the token and recreate it. Service accounts are only available for workspaces that are compatible with Grafana version 9 and above.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tokens.with_raw_response.list_workspace_service_account_tokens(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkspaceServiceAccountTokensResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkspaceServiceAccountTokensErrorBody
```

**Async**

```python
result = await async_client.tokens.with_raw_response.list_workspace_service_account_tokens(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkspaceServiceAccountTokensResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkspaceServiceAccountTokensErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>service_account_id</code> | <code>str</code> | The ID of the service account for which to return tokens. |
| <code>workspace_id</code> | <code>str</code> | The ID of the workspace for which to return tokens. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of tokens to include in the results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of service accounts to return. (You receive this token from a previous ListWorkspaceServiceAccountTokens operation.)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[ListWorkspaceServiceAccountTokensResponse](amazon_managed_grafana/models/list_workspace_service_account_tokens_response.py), [ListWorkspaceServiceAccountTokensErrorBody](amazon_managed_grafana/errors/list_workspace_service_account_tokens_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListWorkspaceServiceAccountTokensResponse](amazon_managed_grafana/models/list_workspace_service_account_tokens_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListWorkspaceServiceAccountTokensErrorBody](amazon_managed_grafana/errors/list_workspace_service_account_tokens_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_managed_grafana/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Versions

> Source: [Versions](amazon_managed_grafana/apis/versions.py)

<details>
<summary><code>def list_versions(*, max_results: int | None = None, next_token: str | None = None, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListVersionsResponse, ListVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists available versions of Grafana. These are available when calling CreateWorkspace. Optionally, include a workspace to list the versions to which it can be upgraded.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.list_versions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVersionsErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.list_versions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to include in the response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token to use when requesting the next set of results. You receive this token from a previous ListVersions operation.<br>**Default**: <code>None</code> |
| <code>workspace_id</code> | <code>str \| None</code> | The ID of the workspace to list the available upgrade versions. If not included, lists all versions of Grafana that are supported for CreateWorkspace.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[ListVersionsResponse](amazon_managed_grafana/models/list_versions_response.py), [ListVersionsErrorBody](amazon_managed_grafana/errors/list_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListVersionsResponse](amazon_managed_grafana/models/list_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListVersionsErrorBody](amazon_managed_grafana/errors/list_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Workspaces

> Source: [Workspaces](amazon_managed_grafana/apis/workspaces.py)

<details>
<summary><code>def associate_license(workspace_id: str, license_type: str, *, grafana_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AssociateLicenseResponse, AssociateLicenseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns a Grafana Enterprise license to a workspace. To upgrade, you must use ENTERPRISE for the licenseType, and pass in a valid Grafana Labs token for the grafanaToken. Upgrading to Grafana Enterprise incurs additional fees. For more information, see Upgrade a workspace to Grafana Enterprise.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.associate_license("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateLicenseResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateLicenseErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.associate_license("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateLicenseResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateLicenseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workspace_id</code> | <code>str</code> | The ID of the workspace to associate the license with. |
| <code>license_type</code> | <code>str</code> | The type of license to associate with the workspace. Amazon Managed Grafana workspaces no longer support Grafana Enterprise free trials. |
| <code>grafana_token</code> | <code>str \| None</code> | A token from Grafana Labs that ties your Amazon Web Services account with a Grafana Labs account. For more information, see Link your account with Grafana Labs.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[AssociateLicenseResponse](amazon_managed_grafana/models/associate_license_response.py), [AssociateLicenseErrorBody](amazon_managed_grafana/errors/associate_license_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AssociateLicenseResponse](amazon_managed_grafana/models/associate_license_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AssociateLicenseErrorBody](amazon_managed_grafana/errors/associate_license_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_workspace(*, body: WorkspacesRequest | WorkspacesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateWorkspaceResponse, CreateWorkspaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a workspace. In a workspace, you can create Grafana dashboards and visualizations to analyze your metrics, logs, and traces. You don't have to build, package, or deploy any hardware to run the Grafana server. Don't use CreateWorkspace to modify an existing workspace. Instead, use UpdateWorkspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.create_workspace()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateWorkspaceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWorkspaceErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.create_workspace()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateWorkspaceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWorkspaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[WorkspacesRequest](amazon_managed_grafana/models/workspaces_request.py) \| [WorkspacesRequestDict](amazon_managed_grafana/models/workspaces_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[CreateWorkspaceResponse](amazon_managed_grafana/models/create_workspace_response.py), [CreateWorkspaceErrorBody](amazon_managed_grafana/errors/create_workspace_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateWorkspaceResponse](amazon_managed_grafana/models/create_workspace_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateWorkspaceErrorBody](amazon_managed_grafana/errors/create_workspace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_managed_grafana/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_managed_grafana/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_workspace_api_key(workspace_id: str, *, body: WorkspacesApikeysRequest | WorkspacesApikeysRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateWorkspaceApiKeyResponse, CreateWorkspaceApiKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Grafana API key for the workspace. This key can be used to authenticate requests sent to the workspace's HTTP API. See for available APIs and example requests. In workspaces compatible with Grafana version 9 or above, use workspace service accounts instead of API keys. API keys will be removed in a future release.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.create_workspace_api_key("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateWorkspaceApiKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWorkspaceApiKeyErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.create_workspace_api_key("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateWorkspaceApiKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWorkspaceApiKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workspace_id</code> | <code>str</code> | The ID of the workspace to create an API key. |
| <code>body</code> | <code>[WorkspacesApikeysRequest](amazon_managed_grafana/models/workspaces_apikeys_request.py) \| [WorkspacesApikeysRequestDict](amazon_managed_grafana/models/workspaces_apikeys_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[CreateWorkspaceApiKeyResponse](amazon_managed_grafana/models/create_workspace_api_key_response.py), [CreateWorkspaceApiKeyErrorBody](amazon_managed_grafana/errors/create_workspace_api_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateWorkspaceApiKeyResponse](amazon_managed_grafana/models/create_workspace_api_key_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateWorkspaceApiKeyErrorBody](amazon_managed_grafana/errors/create_workspace_api_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_managed_grafana/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_managed_grafana/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_workspace(workspace_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteWorkspaceResponse, DeleteWorkspaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an Amazon Managed Grafana workspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.delete_workspace("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteWorkspaceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWorkspaceErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.delete_workspace("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteWorkspaceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWorkspaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workspace_id</code> | <code>str</code> | The ID of the workspace to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[DeleteWorkspaceResponse](amazon_managed_grafana/models/delete_workspace_response.py), [DeleteWorkspaceErrorBody](amazon_managed_grafana/errors/delete_workspace_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteWorkspaceResponse](amazon_managed_grafana/models/delete_workspace_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteWorkspaceErrorBody](amazon_managed_grafana/errors/delete_workspace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_managed_grafana/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_workspace_api_key(key_name: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteWorkspaceApiKeyResponse, DeleteWorkspaceApiKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Grafana API key for the workspace. In workspaces compatible with Grafana version 9 or above, use workspace service accounts instead of API keys. API keys will be removed in a future release.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.delete_workspace_api_key("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteWorkspaceApiKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWorkspaceApiKeyErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.delete_workspace_api_key(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteWorkspaceApiKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWorkspaceApiKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>key_name</code> | <code>str</code> | The name of the API key to delete. |
| <code>workspace_id</code> | <code>str</code> | The ID of the workspace to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[DeleteWorkspaceApiKeyResponse](amazon_managed_grafana/models/delete_workspace_api_key_response.py), [DeleteWorkspaceApiKeyErrorBody](amazon_managed_grafana/errors/delete_workspace_api_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteWorkspaceApiKeyResponse](amazon_managed_grafana/models/delete_workspace_api_key_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteWorkspaceApiKeyErrorBody](amazon_managed_grafana/errors/delete_workspace_api_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_managed_grafana/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_workspace(workspace_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeWorkspaceResponse, DescribeWorkspaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays information about one Amazon Managed Grafana workspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.describe_workspace("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeWorkspaceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeWorkspaceErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.describe_workspace("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeWorkspaceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeWorkspaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workspace_id</code> | <code>str</code> | The ID of the workspace to display information about. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[DescribeWorkspaceResponse](amazon_managed_grafana/models/describe_workspace_response.py), [DescribeWorkspaceErrorBody](amazon_managed_grafana/errors/describe_workspace_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeWorkspaceResponse](amazon_managed_grafana/models/describe_workspace_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeWorkspaceErrorBody](amazon_managed_grafana/errors/describe_workspace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_workspace_authentication(workspace_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeWorkspaceAuthenticationResponse, DescribeWorkspaceAuthenticationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays information about the authentication methods used in one Amazon Managed Grafana workspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.describe_workspace_authentication("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeWorkspaceAuthenticationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeWorkspaceAuthenticationErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.describe_workspace_authentication("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeWorkspaceAuthenticationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeWorkspaceAuthenticationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workspace_id</code> | <code>str</code> | The ID of the workspace to return authentication information about. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[DescribeWorkspaceAuthenticationResponse](amazon_managed_grafana/models/describe_workspace_authentication_response.py), [DescribeWorkspaceAuthenticationErrorBody](amazon_managed_grafana/errors/describe_workspace_authentication_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeWorkspaceAuthenticationResponse](amazon_managed_grafana/models/describe_workspace_authentication_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeWorkspaceAuthenticationErrorBody](amazon_managed_grafana/errors/describe_workspace_authentication_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_managed_grafana/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_workspace_configuration(workspace_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeWorkspaceConfigurationResponse, DescribeWorkspaceConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the current configuration string for the given workspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.describe_workspace_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeWorkspaceConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeWorkspaceConfigurationErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.describe_workspace_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeWorkspaceConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeWorkspaceConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workspace_id</code> | <code>str</code> | The ID of the workspace to get configuration information for. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[DescribeWorkspaceConfigurationResponse](amazon_managed_grafana/models/describe_workspace_configuration_response.py), [DescribeWorkspaceConfigurationErrorBody](amazon_managed_grafana/errors/describe_workspace_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeWorkspaceConfigurationResponse](amazon_managed_grafana/models/describe_workspace_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeWorkspaceConfigurationErrorBody](amazon_managed_grafana/errors/describe_workspace_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_license(workspace_id: str, license_type: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisassociateLicenseResponse, DisassociateLicenseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the Grafana Enterprise license from a workspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.disassociate_license("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateLicenseResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateLicenseErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.disassociate_license(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateLicenseResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateLicenseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workspace_id</code> | <code>str</code> | The ID of the workspace to remove the Grafana Enterprise license from. |
| <code>license_type</code> | <code>str</code> | The type of license to remove from the workspace. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[DisassociateLicenseResponse](amazon_managed_grafana/models/disassociate_license_response.py), [DisassociateLicenseErrorBody](amazon_managed_grafana/errors/disassociate_license_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisassociateLicenseResponse](amazon_managed_grafana/models/disassociate_license_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateLicenseErrorBody](amazon_managed_grafana/errors/disassociate_license_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_permissions(workspace_id: str, *, max_results: int | None = None, next_token: str | None = None, user_type: str | None = None, user_id: str | None = None, group_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPermissionsResponse, ListPermissionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the users and groups who have the Grafana Admin and Editor roles in this workspace. If you use this operation without specifying userId or groupId, the operation returns the roles of all users and groups. If you specify a userId or a groupId, only the roles for that user or group are returned. If you do this, you can specify only one userId or one groupId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.list_permissions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPermissionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPermissionsErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.list_permissions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPermissionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPermissionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workspace_id</code> | <code>str</code> | The ID of the workspace to list permissions for. This parameter is required. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to include in the response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token to use when requesting the next set of results. You received this token from a previous ListPermissions operation.<br>**Default**: <code>None</code> |
| <code>user_type</code> | <code>str \| None</code> | (Optional) If you specify SSO_USER, then only the permissions of IAM Identity Center users are returned. If you specify SSO_GROUP, only the permissions of IAM Identity Center groups are returned.<br>**Default**: <code>None</code> |
| <code>user_id</code> | <code>str \| None</code> | (Optional) Limits the results to only the user that matches this ID.<br>**Default**: <code>None</code> |
| <code>group_id</code> | <code>str \| None</code> | (Optional) Limits the results to only the group that matches this ID.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[ListPermissionsResponse](amazon_managed_grafana/models/list_permissions_response.py), [ListPermissionsErrorBody](amazon_managed_grafana/errors/list_permissions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPermissionsResponse](amazon_managed_grafana/models/list_permissions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPermissionsErrorBody](amazon_managed_grafana/errors/list_permissions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_workspaces(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListWorkspacesResponse, ListWorkspacesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of Amazon Managed Grafana workspaces in the account, with some information about each workspace. For more complete information about one workspace, use DescribeWorkspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.list_workspaces()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkspacesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkspacesErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.list_workspaces()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkspacesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkspacesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of workspaces to include in the results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of workspaces to return. (You receive this token from a previous ListWorkspaces operation.)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[ListWorkspacesResponse](amazon_managed_grafana/models/list_workspaces_response.py), [ListWorkspacesErrorBody](amazon_managed_grafana/errors/list_workspaces_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListWorkspacesResponse](amazon_managed_grafana/models/list_workspaces_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListWorkspacesErrorBody](amazon_managed_grafana/errors/list_workspaces_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_permissions(workspace_id: str, *, body: WorkspacesPermissionsRequest | WorkspacesPermissionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdatePermissionsResponse, UpdatePermissionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates which users in a workspace have the Grafana Admin or Editor roles.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.update_permissions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePermissionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePermissionsErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.update_permissions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePermissionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePermissionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workspace_id</code> | <code>str</code> | The ID of the workspace to update. |
| <code>body</code> | <code>[WorkspacesPermissionsRequest](amazon_managed_grafana/models/workspaces_permissions_request.py) \| [WorkspacesPermissionsRequestDict](amazon_managed_grafana/models/workspaces_permissions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[UpdatePermissionsResponse](amazon_managed_grafana/models/update_permissions_response.py), [UpdatePermissionsErrorBody](amazon_managed_grafana/errors/update_permissions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdatePermissionsResponse](amazon_managed_grafana/models/update_permissions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdatePermissionsErrorBody](amazon_managed_grafana/errors/update_permissions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_workspace(workspace_id: str, *, body: WorkspacesRequestUpdateWorkspace | WorkspacesRequestUpdateWorkspaceDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateWorkspaceResponse, UpdateWorkspaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies an existing Amazon Managed Grafana workspace. If you use this operation and omit any optional parameters, the existing values of those parameters are not changed. To modify the user authentication methods that the workspace uses, such as SAML or IAM Identity Center, use UpdateWorkspaceAuthentication. To modify which users in the workspace have the Admin and Editor Grafana roles, use UpdatePermissions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.update_workspace("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateWorkspaceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWorkspaceErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.update_workspace("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateWorkspaceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWorkspaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workspace_id</code> | <code>str</code> | The ID of the workspace to update. |
| <code>body</code> | <code>[WorkspacesRequestUpdateWorkspace](amazon_managed_grafana/models/workspaces_request_update_workspace.py) \| [WorkspacesRequestUpdateWorkspaceDict](amazon_managed_grafana/models/workspaces_request_update_workspace.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[UpdateWorkspaceResponse](amazon_managed_grafana/models/update_workspace_response.py), [UpdateWorkspaceErrorBody](amazon_managed_grafana/errors/update_workspace_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateWorkspaceResponse](amazon_managed_grafana/models/update_workspace_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateWorkspaceErrorBody](amazon_managed_grafana/errors/update_workspace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_managed_grafana/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_workspace_authentication(workspace_id: str, *, body: WorkspacesAuthenticationRequest | WorkspacesAuthenticationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateWorkspaceAuthenticationResponse, UpdateWorkspaceAuthenticationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this operation to define the identity provider (IdP) that this workspace authenticates users from, using SAML. You can also map SAML assertion attributes to workspace user information and define which groups in the assertion attribute are to have the Admin and Editor roles in the workspace. Changes to the authentication method for a workspace may take a few minutes to take effect.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.update_workspace_authentication("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateWorkspaceAuthenticationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWorkspaceAuthenticationErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.update_workspace_authentication("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateWorkspaceAuthenticationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWorkspaceAuthenticationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workspace_id</code> | <code>str</code> | The ID of the workspace to update the authentication for. |
| <code>body</code> | <code>[WorkspacesAuthenticationRequest](amazon_managed_grafana/models/workspaces_authentication_request.py) \| [WorkspacesAuthenticationRequestDict](amazon_managed_grafana/models/workspaces_authentication_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;[UpdateWorkspaceAuthenticationResponse](amazon_managed_grafana/models/update_workspace_authentication_response.py), [UpdateWorkspaceAuthenticationErrorBody](amazon_managed_grafana/errors/update_workspace_authentication_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateWorkspaceAuthenticationResponse](amazon_managed_grafana/models/update_workspace_authentication_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateWorkspaceAuthenticationErrorBody](amazon_managed_grafana/errors/update_workspace_authentication_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_managed_grafana/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_workspace_configuration(workspace_id: str, *, body: WorkspacesConfigurationRequest | WorkspacesConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateWorkspaceConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the configuration string for the given workspace

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.update_workspace_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWorkspaceConfigurationErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.update_workspace_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWorkspaceConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workspace_id</code> | <code>str</code> | The ID of the workspace to update. |
| <code>body</code> | <code>[WorkspacesConfigurationRequest](amazon_managed_grafana/models/workspaces_configuration_request.py) \| [WorkspacesConfigurationRequestDict](amazon_managed_grafana/models/workspaces_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_managed_grafana/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_managed_grafana/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateWorkspaceConfigurationErrorBody](amazon_managed_grafana/errors/update_workspace_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateWorkspaceConfigurationErrorBody](amazon_managed_grafana/errors/update_workspace_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_managed_grafana/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_managed_grafana/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_managed_grafana/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_managed_grafana/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_managed_grafana/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_managed_grafana/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_managed_grafana/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

