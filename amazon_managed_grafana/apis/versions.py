from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.list_versions_error import ListVersionsErrorBody, list_versions_error_mapper
from ..models.list_versions_response import ListVersionsResponse
from ..server.server import Server


class Versions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VersionsWithRawResponse(client, server, auth)

    def list_versions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListVersionsResponse:
        """Lists available versions of Grafana. These are available when calling CreateWorkspace. Optionally, include a
        workspace to list the versions to which it can be upgraded.

        Args:
            max_results: The maximum number of results to include in the response.
            next_token: The token to use when requesting the next set of results. You receive this token from a previous
                ListVersions operation.
            workspace_id: The ID of the workspace to list the available upgrade versions. If not included, lists all
                versions of Grafana that are supported for CreateWorkspace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_versions(
                max_results=max_results,
                next_token=next_token,
                workspace_id=workspace_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> VersionsWithRawResponse:
        return self._with_raw_response


class AsyncVersions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVersionsWithRawResponse(client, server, auth)

    async def list_versions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListVersionsResponse:
        """Lists available versions of Grafana. These are available when calling CreateWorkspace. Optionally, include a
        workspace to list the versions to which it can be upgraded.

        Args:
            max_results: The maximum number of results to include in the response.
            next_token: The token to use when requesting the next set of results. You receive this token from a previous
                ListVersions operation.
            workspace_id: The ID of the workspace to list the available upgrade versions. If not included, lists all
                versions of Grafana that are supported for CreateWorkspace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_versions(
                max_results=max_results,
                next_token=next_token,
                workspace_id=workspace_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncVersionsWithRawResponse:
        return self._with_raw_response


class VersionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_versions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListVersionsResponse, ListVersionsErrorBody]:
        """Lists available versions of Grafana. These are available when calling CreateWorkspace. Optionally, include a
        workspace to list the versions to which it can be upgraded.

        Args:
            max_results: The maximum number of results to include in the response.
            next_token: The token to use when requesting the next set of results. You receive this token from a previous
                ListVersions operation.
            workspace_id: The ID of the workspace to list the available upgrade versions. If not included, lists all
                versions of Grafana that are supported for CreateWorkspace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/versions"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("workspace-id", workspace_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListVersionsResponse],
            error_mapper=list_versions_error_mapper,
            request_options=request_options,
        )


class AsyncVersionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_versions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListVersionsResponse, ListVersionsErrorBody]:
        """Lists available versions of Grafana. These are available when calling CreateWorkspace. Optionally, include a
        workspace to list the versions to which it can be upgraded.

        Args:
            max_results: The maximum number of results to include in the response.
            next_token: The token to use when requesting the next set of results. You receive this token from a previous
                ListVersions operation.
            workspace_id: The ID of the workspace to list the available upgrade versions. If not included, lists all
                versions of Grafana that are supported for CreateWorkspace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/versions"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("workspace-id", workspace_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListVersionsResponse],
            error_mapper=list_versions_error_mapper,
            request_options=request_options,
        )
