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
from ..errors.create_workspace_service_account_error import (
    CreateWorkspaceServiceAccountErrorBody,
    create_workspace_service_account_error_mapper,
)
from ..errors.delete_workspace_service_account_error import (
    DeleteWorkspaceServiceAccountErrorBody,
    delete_workspace_service_account_error_mapper,
)
from ..errors.list_workspace_service_accounts_error import (
    ListWorkspaceServiceAccountsErrorBody,
    list_workspace_service_accounts_error_mapper,
)
from ..models.create_workspace_service_account_response import CreateWorkspaceServiceAccountResponse
from ..models.delete_workspace_service_account_response import DeleteWorkspaceServiceAccountResponse
from ..models.list_workspace_service_accounts_response import ListWorkspaceServiceAccountsResponse
from ..models.workspaces_serviceaccounts_request import (
    WorkspacesServiceaccountsRequest,
    WorkspacesServiceaccountsRequestDict,
)
from ..server.server import Server


class Serviceaccounts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ServiceaccountsWithRawResponse(client, server, auth)

    def create_workspace_service_account(
        self,
        workspace_id: str,
        *,
        body: WorkspacesServiceaccountsRequest | WorkspacesServiceaccountsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateWorkspaceServiceAccountResponse:
        """Creates a service account for the workspace. A service account can be used to call Grafana HTTP APIs, and run
        automated workloads. After creating the service account with the correct GrafanaRole for your use case, use
        CreateWorkspaceServiceAccountToken to create a token that can be used to authenticate and authorize Grafana HTTP
        API calls. You can only create service accounts for workspaces that are compatible with Grafana version 9 and
        above. For more information about service accounts, see Service accounts in the Amazon Managed Grafana User
        Guide. For more information about the Grafana HTTP APIs, see Using Grafana HTTP APIs in the Amazon Managed
        Grafana User Guide.

        Args:
            workspace_id: The ID of the workspace within which to create the service account.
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
            self._with_raw_response.create_workspace_service_account(
                workspace_id, body=body, request_options=request_options
            ),
        )

    def delete_workspace_service_account(
        self, service_account_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteWorkspaceServiceAccountResponse:
        """Deletes a workspace service account from the workspace. This will delete any tokens created for the service
        account, as well. If the tokens are currently in use, the will fail to authenticate / authorize after they are
        deleted. Service accounts are only available for workspaces that are compatible with Grafana version 9 and
        above.

        Args:
            service_account_id: The ID of the service account to delete.
            workspace_id: The ID of the workspace where the service account resides.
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
            self._with_raw_response.delete_workspace_service_account(
                service_account_id, workspace_id, request_options=request_options
            ),
        )

    def list_workspace_service_accounts(
        self,
        workspace_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWorkspaceServiceAccountsResponse:
        """Returns a list of service accounts for a workspace. Service accounts are only available for workspaces that
        are compatible with Grafana version 9 and above.

        Args:
            workspace_id: The workspace for which to list service accounts.
            max_results: The maximum number of service accounts to include in the results.
            next_token: The token for the next set of service accounts to return. (You receive this token from a
                previous ListWorkspaceServiceAccounts operation.)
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
            self._with_raw_response.list_workspace_service_accounts(
                workspace_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ServiceaccountsWithRawResponse:
        return self._with_raw_response


class AsyncServiceaccounts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncServiceaccountsWithRawResponse(client, server, auth)

    async def create_workspace_service_account(
        self,
        workspace_id: str,
        *,
        body: WorkspacesServiceaccountsRequest | WorkspacesServiceaccountsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateWorkspaceServiceAccountResponse:
        """Creates a service account for the workspace. A service account can be used to call Grafana HTTP APIs, and run
        automated workloads. After creating the service account with the correct GrafanaRole for your use case, use
        CreateWorkspaceServiceAccountToken to create a token that can be used to authenticate and authorize Grafana HTTP
        API calls. You can only create service accounts for workspaces that are compatible with Grafana version 9 and
        above. For more information about service accounts, see Service accounts in the Amazon Managed Grafana User
        Guide. For more information about the Grafana HTTP APIs, see Using Grafana HTTP APIs in the Amazon Managed
        Grafana User Guide.

        Args:
            workspace_id: The ID of the workspace within which to create the service account.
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
            await self._with_raw_response.create_workspace_service_account(
                workspace_id, body=body, request_options=request_options
            ),
        )

    async def delete_workspace_service_account(
        self, service_account_id: str, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteWorkspaceServiceAccountResponse:
        """Deletes a workspace service account from the workspace. This will delete any tokens created for the service
        account, as well. If the tokens are currently in use, the will fail to authenticate / authorize after they are
        deleted. Service accounts are only available for workspaces that are compatible with Grafana version 9 and
        above.

        Args:
            service_account_id: The ID of the service account to delete.
            workspace_id: The ID of the workspace where the service account resides.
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
            await self._with_raw_response.delete_workspace_service_account(
                service_account_id, workspace_id, request_options=request_options
            ),
        )

    async def list_workspace_service_accounts(
        self,
        workspace_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWorkspaceServiceAccountsResponse:
        """Returns a list of service accounts for a workspace. Service accounts are only available for workspaces that
        are compatible with Grafana version 9 and above.

        Args:
            workspace_id: The workspace for which to list service accounts.
            max_results: The maximum number of service accounts to include in the results.
            next_token: The token for the next set of service accounts to return. (You receive this token from a
                previous ListWorkspaceServiceAccounts operation.)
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
            await self._with_raw_response.list_workspace_service_accounts(
                workspace_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncServiceaccountsWithRawResponse:
        return self._with_raw_response


class ServiceaccountsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_workspace_service_account(
        self,
        workspace_id: str,
        *,
        body: WorkspacesServiceaccountsRequest | WorkspacesServiceaccountsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWorkspaceServiceAccountResponse, CreateWorkspaceServiceAccountErrorBody]:
        """Creates a service account for the workspace. A service account can be used to call Grafana HTTP APIs, and run
        automated workloads. After creating the service account with the correct GrafanaRole for your use case, use
        CreateWorkspaceServiceAccountToken to create a token that can be used to authenticate and authorize Grafana HTTP
        API calls. You can only create service accounts for workspaces that are compatible with Grafana version 9 and
        above. For more information about service accounts, see Service accounts in the Amazon Managed Grafana User
        Guide. For more information about the Grafana HTTP APIs, see Using Grafana HTTP APIs in the Amazon Managed
        Grafana User Guide.

        Args:
            workspace_id: The ID of the workspace within which to create the service account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces/{workspaceId}/serviceaccounts"),
            path_params=[param[str]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesServiceaccountsRequest | WorkspacesServiceaccountsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateWorkspaceServiceAccountResponse],
            error_mapper=create_workspace_service_account_error_mapper,
            request_options=request_options,
        )

    def delete_workspace_service_account(
        self, service_account_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteWorkspaceServiceAccountResponse, DeleteWorkspaceServiceAccountErrorBody]:
        """Deletes a workspace service account from the workspace. This will delete any tokens created for the service
        account, as well. If the tokens are currently in use, the will fail to authenticate / authorize after they are
        deleted. Service accounts are only available for workspaces that are compatible with Grafana version 9 and
        above.

        Args:
            service_account_id: The ID of the service account to delete.
            workspace_id: The ID of the workspace where the service account resides.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workspaces/{workspaceId}/serviceaccounts/{serviceAccountId}"),
            path_params=[param[str]("serviceAccountId", service_account_id), param[str]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteWorkspaceServiceAccountResponse],
            error_mapper=delete_workspace_service_account_error_mapper,
            request_options=request_options,
        )

    def list_workspace_service_accounts(
        self,
        workspace_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkspaceServiceAccountsResponse, ListWorkspaceServiceAccountsErrorBody]:
        """Returns a list of service accounts for a workspace. Service accounts are only available for workspaces that
        are compatible with Grafana version 9 and above.

        Args:
            workspace_id: The workspace for which to list service accounts.
            max_results: The maximum number of service accounts to include in the results.
            next_token: The token for the next set of service accounts to return. (You receive this token from a
                previous ListWorkspaceServiceAccounts operation.)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{workspaceId}/serviceaccounts"),
            path_params=[param[str]("workspaceId", workspace_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWorkspaceServiceAccountsResponse],
            error_mapper=list_workspace_service_accounts_error_mapper,
            request_options=request_options,
        )


class AsyncServiceaccountsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_workspace_service_account(
        self,
        workspace_id: str,
        *,
        body: WorkspacesServiceaccountsRequest | WorkspacesServiceaccountsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWorkspaceServiceAccountResponse, CreateWorkspaceServiceAccountErrorBody]:
        """Creates a service account for the workspace. A service account can be used to call Grafana HTTP APIs, and run
        automated workloads. After creating the service account with the correct GrafanaRole for your use case, use
        CreateWorkspaceServiceAccountToken to create a token that can be used to authenticate and authorize Grafana HTTP
        API calls. You can only create service accounts for workspaces that are compatible with Grafana version 9 and
        above. For more information about service accounts, see Service accounts in the Amazon Managed Grafana User
        Guide. For more information about the Grafana HTTP APIs, see Using Grafana HTTP APIs in the Amazon Managed
        Grafana User Guide.

        Args:
            workspace_id: The ID of the workspace within which to create the service account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces/{workspaceId}/serviceaccounts"),
            path_params=[param[str]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesServiceaccountsRequest | WorkspacesServiceaccountsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateWorkspaceServiceAccountResponse],
            error_mapper=create_workspace_service_account_error_mapper,
            request_options=request_options,
        )

    async def delete_workspace_service_account(
        self, service_account_id: str, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteWorkspaceServiceAccountResponse, DeleteWorkspaceServiceAccountErrorBody]:
        """Deletes a workspace service account from the workspace. This will delete any tokens created for the service
        account, as well. If the tokens are currently in use, the will fail to authenticate / authorize after they are
        deleted. Service accounts are only available for workspaces that are compatible with Grafana version 9 and
        above.

        Args:
            service_account_id: The ID of the service account to delete.
            workspace_id: The ID of the workspace where the service account resides.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workspaces/{workspaceId}/serviceaccounts/{serviceAccountId}"),
            path_params=[param[str]("serviceAccountId", service_account_id), param[str]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteWorkspaceServiceAccountResponse],
            error_mapper=delete_workspace_service_account_error_mapper,
            request_options=request_options,
        )

    async def list_workspace_service_accounts(
        self,
        workspace_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkspaceServiceAccountsResponse, ListWorkspaceServiceAccountsErrorBody]:
        """Returns a list of service accounts for a workspace. Service accounts are only available for workspaces that
        are compatible with Grafana version 9 and above.

        Args:
            workspace_id: The workspace for which to list service accounts.
            max_results: The maximum number of service accounts to include in the results.
            next_token: The token for the next set of service accounts to return. (You receive this token from a
                previous ListWorkspaceServiceAccounts operation.)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{workspaceId}/serviceaccounts"),
            path_params=[param[str]("workspaceId", workspace_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWorkspaceServiceAccountsResponse],
            error_mapper=list_workspace_service_accounts_error_mapper,
            request_options=request_options,
        )
