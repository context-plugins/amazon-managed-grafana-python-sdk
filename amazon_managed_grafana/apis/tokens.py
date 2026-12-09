from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_workspace_service_account_token_error import (
    CreateWorkspaceServiceAccountTokenErrorBody,
    create_workspace_service_account_token_error_mapper,
)
from ..errors.delete_workspace_service_account_token_error import (
    DeleteWorkspaceServiceAccountTokenErrorBody,
    delete_workspace_service_account_token_error_mapper,
)
from ..errors.list_workspace_service_account_tokens_error import (
    ListWorkspaceServiceAccountTokensErrorBody,
    list_workspace_service_account_tokens_error_mapper,
)
from ..models.create_workspace_service_account_token_response import CreateWorkspaceServiceAccountTokenResponse
from ..models.delete_workspace_service_account_token_response import DeleteWorkspaceServiceAccountTokenResponse
from ..models.list_workspace_service_account_tokens_response import ListWorkspaceServiceAccountTokensResponse
from ..models.workspaces_serviceaccounts_tokens_request import (
    WorkspacesServiceaccountsTokensRequest,
    WorkspacesServiceaccountsTokensRequestDict,
)
from ..server.server import Server


class Tokens:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TokensWithRawResponse(client, server, auth)

    def create_workspace_service_account_token(
        self,
        service_account_id: str,
        workspace_id: str,
        *,
        body: WorkspacesServiceaccountsTokensRequest | WorkspacesServiceaccountsTokensRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateWorkspaceServiceAccountTokenResponse:
        """Creates a token that can be used to authenticate and authorize Grafana HTTP API operations for the given
        workspace service account. The service account acts as a user for the API operations, and defines the
        permissions that are used by the API. When you create the service account token, you will receive a key that is
        used when calling Grafana APIs. Do not lose this key, as it will not be retrievable again. If you do lose the
        key, you can delete the token and recreate it to receive a new key. This will disable the initial key. Service
        accounts are only available for workspaces that are compatible with Grafana version 9 and above.

        Args:
            service_account_id: The ID of the service account for which to create a token.
            workspace_id: The ID of the workspace the service account resides within.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_workspace_service_account_token(
                service_account_id, workspace_id, body=body, request_options=request_options
            ),
        )

    def delete_workspace_service_account_token(
        self,
        token_id: str,
        service_account_id: str,
        workspace_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteWorkspaceServiceAccountTokenResponse:
        """Deletes a token for the workspace service account. This will disable the key associated with the token. If
        any automation is currently using the key, it will no longer be authenticated or authorized to perform actions
        with the Grafana HTTP APIs. Service accounts are only available for workspaces that are compatible with Grafana
        version 9 and above.

        Args:
            token_id: The ID of the token to delete.
            service_account_id: The ID of the service account from which to delete the token.
            workspace_id: The ID of the workspace from which to delete the token.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_workspace_service_account_token(
                token_id, service_account_id, workspace_id, request_options=request_options
            ),
        )

    def list_workspace_service_account_tokens(
        self,
        service_account_id: str,
        workspace_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWorkspaceServiceAccountTokensResponse:
        """Returns a list of tokens for a workspace service account. This does not return the key for each token. You
        cannot access keys after they are created. To create a new key, delete the token and recreate it. Service
        accounts are only available for workspaces that are compatible with Grafana version 9 and above.

        Args:
            service_account_id: The ID of the service account for which to return tokens.
            workspace_id: The ID of the workspace for which to return tokens.
            max_results: The maximum number of tokens to include in the results.
            next_token: The token for the next set of service accounts to return. (You receive this token from a
                previous ListWorkspaceServiceAccountTokens operation.)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_workspace_service_account_tokens(
                service_account_id,
                workspace_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> TokensWithRawResponse:
        return self._with_raw_response


class AsyncTokens:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTokensWithRawResponse(client, server, auth)

    async def create_workspace_service_account_token(
        self,
        service_account_id: str,
        workspace_id: str,
        *,
        body: WorkspacesServiceaccountsTokensRequest | WorkspacesServiceaccountsTokensRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateWorkspaceServiceAccountTokenResponse:
        """Creates a token that can be used to authenticate and authorize Grafana HTTP API operations for the given
        workspace service account. The service account acts as a user for the API operations, and defines the
        permissions that are used by the API. When you create the service account token, you will receive a key that is
        used when calling Grafana APIs. Do not lose this key, as it will not be retrievable again. If you do lose the
        key, you can delete the token and recreate it to receive a new key. This will disable the initial key. Service
        accounts are only available for workspaces that are compatible with Grafana version 9 and above.

        Args:
            service_account_id: The ID of the service account for which to create a token.
            workspace_id: The ID of the workspace the service account resides within.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_workspace_service_account_token(
                service_account_id, workspace_id, body=body, request_options=request_options
            ),
        )

    async def delete_workspace_service_account_token(
        self,
        token_id: str,
        service_account_id: str,
        workspace_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteWorkspaceServiceAccountTokenResponse:
        """Deletes a token for the workspace service account. This will disable the key associated with the token. If
        any automation is currently using the key, it will no longer be authenticated or authorized to perform actions
        with the Grafana HTTP APIs. Service accounts are only available for workspaces that are compatible with Grafana
        version 9 and above.

        Args:
            token_id: The ID of the token to delete.
            service_account_id: The ID of the service account from which to delete the token.
            workspace_id: The ID of the workspace from which to delete the token.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_workspace_service_account_token(
                token_id, service_account_id, workspace_id, request_options=request_options
            ),
        )

    async def list_workspace_service_account_tokens(
        self,
        service_account_id: str,
        workspace_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWorkspaceServiceAccountTokensResponse:
        """Returns a list of tokens for a workspace service account. This does not return the key for each token. You
        cannot access keys after they are created. To create a new key, delete the token and recreate it. Service
        accounts are only available for workspaces that are compatible with Grafana version 9 and above.

        Args:
            service_account_id: The ID of the service account for which to return tokens.
            workspace_id: The ID of the workspace for which to return tokens.
            max_results: The maximum number of tokens to include in the results.
            next_token: The token for the next set of service accounts to return. (You receive this token from a
                previous ListWorkspaceServiceAccountTokens operation.)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_workspace_service_account_tokens(
                service_account_id,
                workspace_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTokensWithRawResponse:
        return self._with_raw_response


class TokensWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_workspace_service_account_token(
        self,
        service_account_id: str,
        workspace_id: str,
        *,
        body: WorkspacesServiceaccountsTokensRequest | WorkspacesServiceaccountsTokensRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWorkspaceServiceAccountTokenResponse, CreateWorkspaceServiceAccountTokenErrorBody]:
        """Creates a token that can be used to authenticate and authorize Grafana HTTP API operations for the given
        workspace service account. The service account acts as a user for the API operations, and defines the
        permissions that are used by the API. When you create the service account token, you will receive a key that is
        used when calling Grafana APIs. Do not lose this key, as it will not be retrievable again. If you do lose the
        key, you can delete the token and recreate it to receive a new key. This will disable the initial key. Service
        accounts are only available for workspaces that are compatible with Grafana version 9 and above.

        Args:
            service_account_id: The ID of the service account for which to create a token.
            workspace_id: The ID of the workspace the service account resides within.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces/{workspaceId}/serviceaccounts/{serviceAccountId}/tokens"),
            path_params=[param[str]("serviceAccountId", service_account_id), param[str]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesServiceaccountsTokensRequest | WorkspacesServiceaccountsTokensRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateWorkspaceServiceAccountTokenResponse],
            error_mapper=create_workspace_service_account_token_error_mapper,
            request_options=request_options,
        )

    def delete_workspace_service_account_token(
        self,
        token_id: str,
        service_account_id: str,
        workspace_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteWorkspaceServiceAccountTokenResponse, DeleteWorkspaceServiceAccountTokenErrorBody]:
        """Deletes a token for the workspace service account. This will disable the key associated with the token. If
        any automation is currently using the key, it will no longer be authenticated or authorized to perform actions
        with the Grafana HTTP APIs. Service accounts are only available for workspaces that are compatible with Grafana
        version 9 and above.

        Args:
            token_id: The ID of the token to delete.
            service_account_id: The ID of the service account from which to delete the token.
            workspace_id: The ID of the workspace from which to delete the token.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/workspaces/{workspaceId}/serviceaccounts/{serviceAccountId}/tokens/{tokenId}"
            ),
            path_params=[
                param[str]("tokenId", token_id),
                param[str]("serviceAccountId", service_account_id),
                param[str]("workspaceId", workspace_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteWorkspaceServiceAccountTokenResponse],
            error_mapper=delete_workspace_service_account_token_error_mapper,
            request_options=request_options,
        )

    def list_workspace_service_account_tokens(
        self,
        service_account_id: str,
        workspace_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkspaceServiceAccountTokensResponse, ListWorkspaceServiceAccountTokensErrorBody]:
        """Returns a list of tokens for a workspace service account. This does not return the key for each token. You
        cannot access keys after they are created. To create a new key, delete the token and recreate it. Service
        accounts are only available for workspaces that are compatible with Grafana version 9 and above.

        Args:
            service_account_id: The ID of the service account for which to return tokens.
            workspace_id: The ID of the workspace for which to return tokens.
            max_results: The maximum number of tokens to include in the results.
            next_token: The token for the next set of service accounts to return. (You receive this token from a
                previous ListWorkspaceServiceAccountTokens operation.)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{workspaceId}/serviceaccounts/{serviceAccountId}/tokens"),
            path_params=[param[str]("serviceAccountId", service_account_id), param[str]("workspaceId", workspace_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWorkspaceServiceAccountTokensResponse],
            error_mapper=list_workspace_service_account_tokens_error_mapper,
            request_options=request_options,
        )


class AsyncTokensWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_workspace_service_account_token(
        self,
        service_account_id: str,
        workspace_id: str,
        *,
        body: WorkspacesServiceaccountsTokensRequest | WorkspacesServiceaccountsTokensRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWorkspaceServiceAccountTokenResponse, CreateWorkspaceServiceAccountTokenErrorBody]:
        """Creates a token that can be used to authenticate and authorize Grafana HTTP API operations for the given
        workspace service account. The service account acts as a user for the API operations, and defines the
        permissions that are used by the API. When you create the service account token, you will receive a key that is
        used when calling Grafana APIs. Do not lose this key, as it will not be retrievable again. If you do lose the
        key, you can delete the token and recreate it to receive a new key. This will disable the initial key. Service
        accounts are only available for workspaces that are compatible with Grafana version 9 and above.

        Args:
            service_account_id: The ID of the service account for which to create a token.
            workspace_id: The ID of the workspace the service account resides within.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces/{workspaceId}/serviceaccounts/{serviceAccountId}/tokens"),
            path_params=[param[str]("serviceAccountId", service_account_id), param[str]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesServiceaccountsTokensRequest | WorkspacesServiceaccountsTokensRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateWorkspaceServiceAccountTokenResponse],
            error_mapper=create_workspace_service_account_token_error_mapper,
            request_options=request_options,
        )

    async def delete_workspace_service_account_token(
        self,
        token_id: str,
        service_account_id: str,
        workspace_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteWorkspaceServiceAccountTokenResponse, DeleteWorkspaceServiceAccountTokenErrorBody]:
        """Deletes a token for the workspace service account. This will disable the key associated with the token. If
        any automation is currently using the key, it will no longer be authenticated or authorized to perform actions
        with the Grafana HTTP APIs. Service accounts are only available for workspaces that are compatible with Grafana
        version 9 and above.

        Args:
            token_id: The ID of the token to delete.
            service_account_id: The ID of the service account from which to delete the token.
            workspace_id: The ID of the workspace from which to delete the token.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/workspaces/{workspaceId}/serviceaccounts/{serviceAccountId}/tokens/{tokenId}"
            ),
            path_params=[
                param[str]("tokenId", token_id),
                param[str]("serviceAccountId", service_account_id),
                param[str]("workspaceId", workspace_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteWorkspaceServiceAccountTokenResponse],
            error_mapper=delete_workspace_service_account_token_error_mapper,
            request_options=request_options,
        )

    async def list_workspace_service_account_tokens(
        self,
        service_account_id: str,
        workspace_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkspaceServiceAccountTokensResponse, ListWorkspaceServiceAccountTokensErrorBody]:
        """Returns a list of tokens for a workspace service account. This does not return the key for each token. You
        cannot access keys after they are created. To create a new key, delete the token and recreate it. Service
        accounts are only available for workspaces that are compatible with Grafana version 9 and above.

        Args:
            service_account_id: The ID of the service account for which to return tokens.
            workspace_id: The ID of the workspace for which to return tokens.
            max_results: The maximum number of tokens to include in the results.
            next_token: The token for the next set of service accounts to return. (You receive this token from a
                previous ListWorkspaceServiceAccountTokens operation.)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{workspaceId}/serviceaccounts/{serviceAccountId}/tokens"),
            path_params=[param[str]("serviceAccountId", service_account_id), param[str]("workspaceId", workspace_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWorkspaceServiceAccountTokensResponse],
            error_mapper=list_workspace_service_account_tokens_error_mapper,
            request_options=request_options,
        )
