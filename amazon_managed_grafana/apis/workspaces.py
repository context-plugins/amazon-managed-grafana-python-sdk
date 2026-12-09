from __future__ import annotations

from typing import Any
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
from ..errors.associate_license_error import AssociateLicenseErrorBody, associate_license_error_mapper
from ..errors.create_workspace_api_key_error import (
    CreateWorkspaceApiKeyErrorBody,
    create_workspace_api_key_error_mapper,
)
from ..errors.create_workspace_error import CreateWorkspaceErrorBody, create_workspace_error_mapper
from ..errors.delete_workspace_api_key_error import (
    DeleteWorkspaceApiKeyErrorBody,
    delete_workspace_api_key_error_mapper,
)
from ..errors.delete_workspace_error import DeleteWorkspaceErrorBody, delete_workspace_error_mapper
from ..errors.describe_workspace_authentication_error import (
    DescribeWorkspaceAuthenticationErrorBody,
    describe_workspace_authentication_error_mapper,
)
from ..errors.describe_workspace_configuration_error import (
    DescribeWorkspaceConfigurationErrorBody,
    describe_workspace_configuration_error_mapper,
)
from ..errors.describe_workspace_error import DescribeWorkspaceErrorBody, describe_workspace_error_mapper
from ..errors.disassociate_license_error import DisassociateLicenseErrorBody, disassociate_license_error_mapper
from ..errors.list_permissions_error import ListPermissionsErrorBody, list_permissions_error_mapper
from ..errors.list_workspaces_error import ListWorkspacesErrorBody, list_workspaces_error_mapper
from ..errors.update_permissions_error import UpdatePermissionsErrorBody, update_permissions_error_mapper
from ..errors.update_workspace_authentication_error import (
    UpdateWorkspaceAuthenticationErrorBody,
    update_workspace_authentication_error_mapper,
)
from ..errors.update_workspace_configuration_error import (
    UpdateWorkspaceConfigurationErrorBody,
    update_workspace_configuration_error_mapper,
)
from ..errors.update_workspace_error import UpdateWorkspaceErrorBody, update_workspace_error_mapper
from ..models.associate_license_response import AssociateLicenseResponse
from ..models.create_workspace_api_key_response import CreateWorkspaceApiKeyResponse
from ..models.create_workspace_response import CreateWorkspaceResponse
from ..models.delete_workspace_api_key_response import DeleteWorkspaceApiKeyResponse
from ..models.delete_workspace_response import DeleteWorkspaceResponse
from ..models.describe_workspace_authentication_response import DescribeWorkspaceAuthenticationResponse
from ..models.describe_workspace_configuration_response import DescribeWorkspaceConfigurationResponse
from ..models.describe_workspace_response import DescribeWorkspaceResponse
from ..models.disassociate_license_response import DisassociateLicenseResponse
from ..models.list_permissions_response import ListPermissionsResponse
from ..models.list_workspaces_response import ListWorkspacesResponse
from ..models.update_permissions_response import UpdatePermissionsResponse
from ..models.update_workspace_authentication_response import UpdateWorkspaceAuthenticationResponse
from ..models.update_workspace_response import UpdateWorkspaceResponse
from ..models.workspaces_apikeys_request import WorkspacesApikeysRequest, WorkspacesApikeysRequestDict
from ..models.workspaces_authentication_request import (
    WorkspacesAuthenticationRequest,
    WorkspacesAuthenticationRequestDict,
)
from ..models.workspaces_configuration_request import WorkspacesConfigurationRequest, WorkspacesConfigurationRequestDict
from ..models.workspaces_permissions_request import WorkspacesPermissionsRequest, WorkspacesPermissionsRequestDict
from ..models.workspaces_request import WorkspacesRequest, WorkspacesRequestDict
from ..models.workspaces_request_update_workspace import (
    WorkspacesRequestUpdateWorkspace,
    WorkspacesRequestUpdateWorkspaceDict,
)
from ..server.server import Server


class Workspaces:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WorkspacesWithRawResponse(client, server, auth)

    def associate_license(
        self,
        workspace_id: str,
        license_type: str,
        *,
        grafana_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateLicenseResponse:
        """Assigns a Grafana Enterprise license to a workspace. To upgrade, you must use ENTERPRISE for the licenseType,
        and pass in a valid Grafana Labs token for the grafanaToken. Upgrading to Grafana Enterprise incurs additional
        fees. For more information, see Upgrade a workspace to Grafana Enterprise.

        Args:
            workspace_id: The ID of the workspace to associate the license with.
            license_type: The type of license to associate with the workspace. Amazon Managed Grafana workspaces no
                longer support Grafana Enterprise free trials.
            grafana_token: A token from Grafana Labs that ties your Amazon Web Services account with a Grafana Labs
                account. For more information, see Link your account with Grafana Labs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.associate_license(
                workspace_id, license_type, grafana_token=grafana_token, request_options=request_options
            ),
        )

    def create_workspace(
        self,
        *,
        body: WorkspacesRequest | WorkspacesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateWorkspaceResponse:
        """Creates a workspace. In a workspace, you can create Grafana dashboards and visualizations to analyze your
        metrics, logs, and traces. You don't have to build, package, or deploy any hardware to run the Grafana server.
        Don't use CreateWorkspace to modify an existing workspace. Instead, use UpdateWorkspace.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_workspace(body=body, request_options=request_options))

    def create_workspace_api_key(
        self,
        workspace_id: str,
        *,
        body: WorkspacesApikeysRequest | WorkspacesApikeysRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateWorkspaceApiKeyResponse:
        """Creates a Grafana API key for the workspace. This key can be used to authenticate requests sent to the
        workspace's HTTP API. See for available APIs and example requests. In workspaces compatible with Grafana version
        9 or above, use workspace service accounts instead of API keys. API keys will be removed in a future release.

        Args:
            workspace_id: The ID of the workspace to create an API key.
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
            self._with_raw_response.create_workspace_api_key(workspace_id, body=body, request_options=request_options)
        )

    def delete_workspace(
        self, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteWorkspaceResponse:
        """Deletes an Amazon Managed Grafana workspace.

        Args:
            workspace_id: The ID of the workspace to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_workspace(workspace_id, request_options=request_options))

    def delete_workspace_api_key(
        self, key_name: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteWorkspaceApiKeyResponse:
        """Deletes a Grafana API key for the workspace. In workspaces compatible with Grafana version 9 or above, use
        workspace service accounts instead of API keys. API keys will be removed in a future release.

        Args:
            key_name: The name of the API key to delete.
            workspace_id: The ID of the workspace to delete.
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
            self._with_raw_response.delete_workspace_api_key(key_name, workspace_id, request_options=request_options)
        )

    def describe_workspace(
        self, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeWorkspaceResponse:
        """Displays information about one Amazon Managed Grafana workspace.

        Args:
            workspace_id: The ID of the workspace to display information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_workspace(workspace_id, request_options=request_options))

    def describe_workspace_authentication(
        self, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeWorkspaceAuthenticationResponse:
        """Displays information about the authentication methods used in one Amazon Managed Grafana workspace.

        Args:
            workspace_id: The ID of the workspace to return authentication information about.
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
            self._with_raw_response.describe_workspace_authentication(workspace_id, request_options=request_options)
        )

    def describe_workspace_configuration(
        self, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeWorkspaceConfigurationResponse:
        """Gets the current configuration string for the given workspace.

        Args:
            workspace_id: The ID of the workspace to get configuration information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ``error`` is ``AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_workspace_configuration(workspace_id, request_options=request_options)
        )

    def disassociate_license(
        self, workspace_id: str, license_type: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DisassociateLicenseResponse:
        """Removes the Grafana Enterprise license from a workspace.

        Args:
            workspace_id: The ID of the workspace to remove the Grafana Enterprise license from.
            license_type: The type of license to remove from the workspace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_license(workspace_id, license_type, request_options=request_options)
        )

    def list_permissions(
        self,
        workspace_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        user_type: str | None = None,
        user_id: str | None = None,
        group_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPermissionsResponse:
        """Lists the users and groups who have the Grafana Admin and Editor roles in this workspace. If you use this
        operation without specifying userId or groupId, the operation returns the roles of all users and groups. If you
        specify a userId or a groupId, only the roles for that user or group are returned. If you do this, you can
        specify only one userId or one groupId.

        Args:
            workspace_id: The ID of the workspace to list permissions for. This parameter is required.
            max_results: The maximum number of results to include in the response.
            next_token: The token to use when requesting the next set of results. You received this token from a
                previous ListPermissions operation.
            user_type: (Optional) If you specify SSO_USER, then only the permissions of IAM Identity Center users are
                returned. If you specify SSO_GROUP, only the permissions of IAM Identity Center groups are returned.
            user_id: (Optional) Limits the results to only the user that matches this ID.
            group_id: (Optional) Limits the results to only the group that matches this ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_permissions(
                workspace_id,
                max_results=max_results,
                next_token=next_token,
                user_type=user_type,
                user_id=user_id,
                group_id=group_id,
                request_options=request_options,
            ),
        )

    def list_workspaces(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWorkspacesResponse:
        """Returns a list of Amazon Managed Grafana workspaces in the account, with some information about each
        workspace. For more complete information about one workspace, use DescribeWorkspace.

        Args:
            max_results: The maximum number of workspaces to include in the results.
            next_token: The token for the next set of workspaces to return. (You receive this token from a previous
                ListWorkspaces operation.)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ``error`` is
                ``AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_workspaces(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_permissions(
        self,
        workspace_id: str,
        *,
        body: WorkspacesPermissionsRequest | WorkspacesPermissionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePermissionsResponse:
        """Updates which users in a workspace have the Grafana Admin or Editor roles.

        Args:
            workspace_id: The ID of the workspace to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_permissions(workspace_id, body=body, request_options=request_options)
        )

    def update_workspace(
        self,
        workspace_id: str,
        *,
        body: WorkspacesRequestUpdateWorkspace | WorkspacesRequestUpdateWorkspaceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateWorkspaceResponse:
        """Modifies an existing Amazon Managed Grafana workspace. If you use this operation and omit any optional
        parameters, the existing values of those parameters are not changed. To modify the user authentication methods
        that the workspace uses, such as SAML or IAM Identity Center, use UpdateWorkspaceAuthentication. To modify which
        users in the workspace have the Admin and Editor Grafana roles, use UpdatePermissions.

        Args:
            workspace_id: The ID of the workspace to update.
            body: The request body.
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
            self._with_raw_response.update_workspace(workspace_id, body=body, request_options=request_options)
        )

    def update_workspace_authentication(
        self,
        workspace_id: str,
        *,
        body: WorkspacesAuthenticationRequest | WorkspacesAuthenticationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateWorkspaceAuthenticationResponse:
        """Use this operation to define the identity provider (IdP) that this workspace authenticates users from, using
        SAML. You can also map SAML assertion attributes to workspace user information and define which groups in the
        assertion attribute are to have the Admin and Editor roles in the workspace. Changes to the authentication
        method for a workspace may take a few minutes to take effect.

        Args:
            workspace_id: The ID of the workspace to update the authentication for.
            body: The request body.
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
            self._with_raw_response.update_workspace_authentication(
                workspace_id, body=body, request_options=request_options
            ),
        )

    def update_workspace_configuration(
        self,
        workspace_id: str,
        *,
        body: WorkspacesConfigurationRequest | WorkspacesConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the configuration string for the given workspace

        Args:
            workspace_id: The ID of the workspace to update.
            body: The request body.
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
            self._with_raw_response.update_workspace_configuration(
                workspace_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> WorkspacesWithRawResponse:
        return self._with_raw_response


class AsyncWorkspaces:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWorkspacesWithRawResponse(client, server, auth)

    async def associate_license(
        self,
        workspace_id: str,
        license_type: str,
        *,
        grafana_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateLicenseResponse:
        """Assigns a Grafana Enterprise license to a workspace. To upgrade, you must use ENTERPRISE for the licenseType,
        and pass in a valid Grafana Labs token for the grafanaToken. Upgrading to Grafana Enterprise incurs additional
        fees. For more information, see Upgrade a workspace to Grafana Enterprise.

        Args:
            workspace_id: The ID of the workspace to associate the license with.
            license_type: The type of license to associate with the workspace. Amazon Managed Grafana workspaces no
                longer support Grafana Enterprise free trials.
            grafana_token: A token from Grafana Labs that ties your Amazon Web Services account with a Grafana Labs
                account. For more information, see Link your account with Grafana Labs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_license(
                workspace_id, license_type, grafana_token=grafana_token, request_options=request_options
            ),
        )

    async def create_workspace(
        self,
        *,
        body: WorkspacesRequest | WorkspacesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateWorkspaceResponse:
        """Creates a workspace. In a workspace, you can create Grafana dashboards and visualizations to analyze your
        metrics, logs, and traces. You don't have to build, package, or deploy any hardware to run the Grafana server.
        Don't use CreateWorkspace to modify an existing workspace. Instead, use UpdateWorkspace.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_workspace(body=body, request_options=request_options))

    async def create_workspace_api_key(
        self,
        workspace_id: str,
        *,
        body: WorkspacesApikeysRequest | WorkspacesApikeysRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateWorkspaceApiKeyResponse:
        """Creates a Grafana API key for the workspace. This key can be used to authenticate requests sent to the
        workspace's HTTP API. See for available APIs and example requests. In workspaces compatible with Grafana version
        9 or above, use workspace service accounts instead of API keys. API keys will be removed in a future release.

        Args:
            workspace_id: The ID of the workspace to create an API key.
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
            await self._with_raw_response.create_workspace_api_key(
                workspace_id, body=body, request_options=request_options
            ),
        )

    async def delete_workspace(
        self, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteWorkspaceResponse:
        """Deletes an Amazon Managed Grafana workspace.

        Args:
            workspace_id: The ID of the workspace to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_workspace(workspace_id, request_options=request_options))

    async def delete_workspace_api_key(
        self, key_name: str, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteWorkspaceApiKeyResponse:
        """Deletes a Grafana API key for the workspace. In workspaces compatible with Grafana version 9 or above, use
        workspace service accounts instead of API keys. API keys will be removed in a future release.

        Args:
            key_name: The name of the API key to delete.
            workspace_id: The ID of the workspace to delete.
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
            await self._with_raw_response.delete_workspace_api_key(
                key_name, workspace_id, request_options=request_options
            ),
        )

    async def describe_workspace(
        self, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeWorkspaceResponse:
        """Displays information about one Amazon Managed Grafana workspace.

        Args:
            workspace_id: The ID of the workspace to display information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.describe_workspace(workspace_id, request_options=request_options))

    async def describe_workspace_authentication(
        self, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeWorkspaceAuthenticationResponse:
        """Displays information about the authentication methods used in one Amazon Managed Grafana workspace.

        Args:
            workspace_id: The ID of the workspace to return authentication information about.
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
            await self._with_raw_response.describe_workspace_authentication(
                workspace_id, request_options=request_options
            ),
        )

    async def describe_workspace_configuration(
        self, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeWorkspaceConfigurationResponse:
        """Gets the current configuration string for the given workspace.

        Args:
            workspace_id: The ID of the workspace to get configuration information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ``error`` is ``AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_workspace_configuration(
                workspace_id, request_options=request_options
            ),
        )

    async def disassociate_license(
        self, workspace_id: str, license_type: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DisassociateLicenseResponse:
        """Removes the Grafana Enterprise license from a workspace.

        Args:
            workspace_id: The ID of the workspace to remove the Grafana Enterprise license from.
            license_type: The type of license to remove from the workspace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_license(
                workspace_id, license_type, request_options=request_options
            ),
        )

    async def list_permissions(
        self,
        workspace_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        user_type: str | None = None,
        user_id: str | None = None,
        group_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPermissionsResponse:
        """Lists the users and groups who have the Grafana Admin and Editor roles in this workspace. If you use this
        operation without specifying userId or groupId, the operation returns the roles of all users and groups. If you
        specify a userId or a groupId, only the roles for that user or group are returned. If you do this, you can
        specify only one userId or one groupId.

        Args:
            workspace_id: The ID of the workspace to list permissions for. This parameter is required.
            max_results: The maximum number of results to include in the response.
            next_token: The token to use when requesting the next set of results. You received this token from a
                previous ListPermissions operation.
            user_type: (Optional) If you specify SSO_USER, then only the permissions of IAM Identity Center users are
                returned. If you specify SSO_GROUP, only the permissions of IAM Identity Center groups are returned.
            user_id: (Optional) Limits the results to only the user that matches this ID.
            group_id: (Optional) Limits the results to only the group that matches this ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_permissions(
                workspace_id,
                max_results=max_results,
                next_token=next_token,
                user_type=user_type,
                user_id=user_id,
                group_id=group_id,
                request_options=request_options,
            ),
        )

    async def list_workspaces(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWorkspacesResponse:
        """Returns a list of Amazon Managed Grafana workspaces in the account, with some information about each
        workspace. For more complete information about one workspace, use DescribeWorkspace.

        Args:
            max_results: The maximum number of workspaces to include in the results.
            next_token: The token for the next set of workspaces to return. (You receive this token from a previous
                ListWorkspaces operation.)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ``error`` is
                ``AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_workspaces(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_permissions(
        self,
        workspace_id: str,
        *,
        body: WorkspacesPermissionsRequest | WorkspacesPermissionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePermissionsResponse:
        """Updates which users in a workspace have the Grafana Admin or Editor roles.

        Args:
            workspace_id: The ID of the workspace to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_permissions(workspace_id, body=body, request_options=request_options)
        )

    async def update_workspace(
        self,
        workspace_id: str,
        *,
        body: WorkspacesRequestUpdateWorkspace | WorkspacesRequestUpdateWorkspaceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateWorkspaceResponse:
        """Modifies an existing Amazon Managed Grafana workspace. If you use this operation and omit any optional
        parameters, the existing values of those parameters are not changed. To modify the user authentication methods
        that the workspace uses, such as SAML or IAM Identity Center, use UpdateWorkspaceAuthentication. To modify which
        users in the workspace have the Admin and Editor Grafana roles, use UpdatePermissions.

        Args:
            workspace_id: The ID of the workspace to update.
            body: The request body.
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
            await self._with_raw_response.update_workspace(workspace_id, body=body, request_options=request_options)
        )

    async def update_workspace_authentication(
        self,
        workspace_id: str,
        *,
        body: WorkspacesAuthenticationRequest | WorkspacesAuthenticationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateWorkspaceAuthenticationResponse:
        """Use this operation to define the identity provider (IdP) that this workspace authenticates users from, using
        SAML. You can also map SAML assertion attributes to workspace user information and define which groups in the
        assertion attribute are to have the Admin and Editor roles in the workspace. Changes to the authentication
        method for a workspace may take a few minutes to take effect.

        Args:
            workspace_id: The ID of the workspace to update the authentication for.
            body: The request body.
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
            await self._with_raw_response.update_workspace_authentication(
                workspace_id, body=body, request_options=request_options
            ),
        )

    async def update_workspace_configuration(
        self,
        workspace_id: str,
        *,
        body: WorkspacesConfigurationRequest | WorkspacesConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the configuration string for the given workspace

        Args:
            workspace_id: The ID of the workspace to update.
            body: The request body.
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
            await self._with_raw_response.update_workspace_configuration(
                workspace_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncWorkspacesWithRawResponse:
        return self._with_raw_response


class WorkspacesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_license(
        self,
        workspace_id: str,
        license_type: str,
        *,
        grafana_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateLicenseResponse, AssociateLicenseErrorBody]:
        """Assigns a Grafana Enterprise license to a workspace. To upgrade, you must use ENTERPRISE for the licenseType,
        and pass in a valid Grafana Labs token for the grafanaToken. Upgrading to Grafana Enterprise incurs additional
        fees. For more information, see Upgrade a workspace to Grafana Enterprise.

        Args:
            workspace_id: The ID of the workspace to associate the license with.
            license_type: The type of license to associate with the workspace. Amazon Managed Grafana workspaces no
                longer support Grafana Enterprise free trials.
            grafana_token: A token from Grafana Labs that ties your Amazon Web Services account with a Grafana Labs
                account. For more information, see Link your account with Grafana Labs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces/{workspaceId}/licenses/{licenseType}"),
            path_params=[param[str]("workspaceId", workspace_id), param[str]("licenseType", license_type)],
            headers=[param[str | None]("Grafana-Token", grafana_token), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociateLicenseResponse],
            error_mapper=associate_license_error_mapper,
            request_options=request_options,
        )

    def create_workspace(
        self,
        *,
        body: WorkspacesRequest | WorkspacesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWorkspaceResponse, CreateWorkspaceErrorBody]:
        """Creates a workspace. In a workspace, you can create Grafana dashboards and visualizations to analyze your
        metrics, logs, and traces. You don't have to build, package, or deploy any hardware to run the Grafana server.
        Don't use CreateWorkspace to modify an existing workspace. Instead, use UpdateWorkspace.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesRequest | WorkspacesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateWorkspaceResponse],
            error_mapper=create_workspace_error_mapper,
            request_options=request_options,
        )

    def create_workspace_api_key(
        self,
        workspace_id: str,
        *,
        body: WorkspacesApikeysRequest | WorkspacesApikeysRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWorkspaceApiKeyResponse, CreateWorkspaceApiKeyErrorBody]:
        """Creates a Grafana API key for the workspace. This key can be used to authenticate requests sent to the
        workspace's HTTP API. See for available APIs and example requests. In workspaces compatible with Grafana version
        9 or above, use workspace service accounts instead of API keys. API keys will be removed in a future release.

        Args:
            workspace_id: The ID of the workspace to create an API key.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces/{workspaceId}/apikeys"),
            path_params=[param[str]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesApikeysRequest | WorkspacesApikeysRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateWorkspaceApiKeyResponse],
            error_mapper=create_workspace_api_key_error_mapper,
            request_options=request_options,
        )

    def delete_workspace(
        self, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteWorkspaceResponse, DeleteWorkspaceErrorBody]:
        """Deletes an Amazon Managed Grafana workspace.

        Args:
            workspace_id: The ID of the workspace to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workspaces/{workspaceId}"),
            path_params=[param[str]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteWorkspaceResponse],
            error_mapper=delete_workspace_error_mapper,
            request_options=request_options,
        )

    def delete_workspace_api_key(
        self, key_name: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteWorkspaceApiKeyResponse, DeleteWorkspaceApiKeyErrorBody]:
        """Deletes a Grafana API key for the workspace. In workspaces compatible with Grafana version 9 or above, use
        workspace service accounts instead of API keys. API keys will be removed in a future release.

        Args:
            key_name: The name of the API key to delete.
            workspace_id: The ID of the workspace to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workspaces/{workspaceId}/apikeys/{keyName}"),
            path_params=[param[str]("keyName", key_name), param[str]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteWorkspaceApiKeyResponse],
            error_mapper=delete_workspace_api_key_error_mapper,
            request_options=request_options,
        )

    def describe_workspace(
        self, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeWorkspaceResponse, DescribeWorkspaceErrorBody]:
        """Displays information about one Amazon Managed Grafana workspace.

        Args:
            workspace_id: The ID of the workspace to display information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{workspaceId}"),
            path_params=[param[str]("workspaceId", workspace_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeWorkspaceResponse],
            error_mapper=describe_workspace_error_mapper,
            request_options=request_options,
        )

    def describe_workspace_authentication(
        self, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeWorkspaceAuthenticationResponse, DescribeWorkspaceAuthenticationErrorBody]:
        """Displays information about the authentication methods used in one Amazon Managed Grafana workspace.

        Args:
            workspace_id: The ID of the workspace to return authentication information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{workspaceId}/authentication"),
            path_params=[param[str]("workspaceId", workspace_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeWorkspaceAuthenticationResponse],
            error_mapper=describe_workspace_authentication_error_mapper,
            request_options=request_options,
        )

    def describe_workspace_configuration(
        self, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeWorkspaceConfigurationResponse, DescribeWorkspaceConfigurationErrorBody]:
        """Gets the current configuration string for the given workspace.

        Args:
            workspace_id: The ID of the workspace to get configuration information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{workspaceId}/configuration"),
            path_params=[param[str]("workspaceId", workspace_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeWorkspaceConfigurationResponse],
            error_mapper=describe_workspace_configuration_error_mapper,
            request_options=request_options,
        )

    def disassociate_license(
        self, workspace_id: str, license_type: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DisassociateLicenseResponse, DisassociateLicenseErrorBody]:
        """Removes the Grafana Enterprise license from a workspace.

        Args:
            workspace_id: The ID of the workspace to remove the Grafana Enterprise license from.
            license_type: The type of license to remove from the workspace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workspaces/{workspaceId}/licenses/{licenseType}"),
            path_params=[param[str]("workspaceId", workspace_id), param[str]("licenseType", license_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DisassociateLicenseResponse],
            error_mapper=disassociate_license_error_mapper,
            request_options=request_options,
        )

    def list_permissions(
        self,
        workspace_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        user_type: str | None = None,
        user_id: str | None = None,
        group_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPermissionsResponse, ListPermissionsErrorBody]:
        """Lists the users and groups who have the Grafana Admin and Editor roles in this workspace. If you use this
        operation without specifying userId or groupId, the operation returns the roles of all users and groups. If you
        specify a userId or a groupId, only the roles for that user or group are returned. If you do this, you can
        specify only one userId or one groupId.

        Args:
            workspace_id: The ID of the workspace to list permissions for. This parameter is required.
            max_results: The maximum number of results to include in the response.
            next_token: The token to use when requesting the next set of results. You received this token from a
                previous ListPermissions operation.
            user_type: (Optional) If you specify SSO_USER, then only the permissions of IAM Identity Center users are
                returned. If you specify SSO_GROUP, only the permissions of IAM Identity Center groups are returned.
            user_id: (Optional) Limits the results to only the user that matches this ID.
            group_id: (Optional) Limits the results to only the group that matches this ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{workspaceId}/permissions"),
            path_params=[param[str]("workspaceId", workspace_id)],
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("userType", user_type),
                param[str | None]("userId", user_id),
                param[str | None]("groupId", group_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPermissionsResponse],
            error_mapper=list_permissions_error_mapper,
            request_options=request_options,
        )

    def list_workspaces(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkspacesResponse, ListWorkspacesErrorBody]:
        """Returns a list of Amazon Managed Grafana workspaces in the account, with some information about each
        workspace. For more complete information about one workspace, use DescribeWorkspace.

        Args:
            max_results: The maximum number of workspaces to include in the results.
            next_token: The token for the next set of workspaces to return. (You receive this token from a previous
                ListWorkspaces operation.)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWorkspacesResponse],
            error_mapper=list_workspaces_error_mapper,
            request_options=request_options,
        )

    def update_permissions(
        self,
        workspace_id: str,
        *,
        body: WorkspacesPermissionsRequest | WorkspacesPermissionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePermissionsResponse, UpdatePermissionsErrorBody]:
        """Updates which users in a workspace have the Grafana Admin or Editor roles.

        Args:
            workspace_id: The ID of the workspace to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/workspaces/{workspaceId}/permissions"),
            path_params=[param[str]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesPermissionsRequest | WorkspacesPermissionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePermissionsResponse],
            error_mapper=update_permissions_error_mapper,
            request_options=request_options,
        )

    def update_workspace(
        self,
        workspace_id: str,
        *,
        body: WorkspacesRequestUpdateWorkspace | WorkspacesRequestUpdateWorkspaceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateWorkspaceResponse, UpdateWorkspaceErrorBody]:
        """Modifies an existing Amazon Managed Grafana workspace. If you use this operation and omit any optional
        parameters, the existing values of those parameters are not changed. To modify the user authentication methods
        that the workspace uses, such as SAML or IAM Identity Center, use UpdateWorkspaceAuthentication. To modify which
        users in the workspace have the Admin and Editor Grafana roles, use UpdatePermissions.

        Args:
            workspace_id: The ID of the workspace to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/workspaces/{workspaceId}"),
            path_params=[param[str]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesRequestUpdateWorkspace | WorkspacesRequestUpdateWorkspaceDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateWorkspaceResponse],
            error_mapper=update_workspace_error_mapper,
            request_options=request_options,
        )

    def update_workspace_authentication(
        self,
        workspace_id: str,
        *,
        body: WorkspacesAuthenticationRequest | WorkspacesAuthenticationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateWorkspaceAuthenticationResponse, UpdateWorkspaceAuthenticationErrorBody]:
        """Use this operation to define the identity provider (IdP) that this workspace authenticates users from, using
        SAML. You can also map SAML assertion attributes to workspace user information and define which groups in the
        assertion attribute are to have the Admin and Editor roles in the workspace. Changes to the authentication
        method for a workspace may take a few minutes to take effect.

        Args:
            workspace_id: The ID of the workspace to update the authentication for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces/{workspaceId}/authentication"),
            path_params=[param[str]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesAuthenticationRequest | WorkspacesAuthenticationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateWorkspaceAuthenticationResponse],
            error_mapper=update_workspace_authentication_error_mapper,
            request_options=request_options,
        )

    def update_workspace_configuration(
        self,
        workspace_id: str,
        *,
        body: WorkspacesConfigurationRequest | WorkspacesConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateWorkspaceConfigurationErrorBody]:
        """Updates the configuration string for the given workspace

        Args:
            workspace_id: The ID of the workspace to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/workspaces/{workspaceId}/configuration"),
            path_params=[param[str]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesConfigurationRequest | WorkspacesConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_workspace_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncWorkspacesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_license(
        self,
        workspace_id: str,
        license_type: str,
        *,
        grafana_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateLicenseResponse, AssociateLicenseErrorBody]:
        """Assigns a Grafana Enterprise license to a workspace. To upgrade, you must use ENTERPRISE for the licenseType,
        and pass in a valid Grafana Labs token for the grafanaToken. Upgrading to Grafana Enterprise incurs additional
        fees. For more information, see Upgrade a workspace to Grafana Enterprise.

        Args:
            workspace_id: The ID of the workspace to associate the license with.
            license_type: The type of license to associate with the workspace. Amazon Managed Grafana workspaces no
                longer support Grafana Enterprise free trials.
            grafana_token: A token from Grafana Labs that ties your Amazon Web Services account with a Grafana Labs
                account. For more information, see Link your account with Grafana Labs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces/{workspaceId}/licenses/{licenseType}"),
            path_params=[param[str]("workspaceId", workspace_id), param[str]("licenseType", license_type)],
            headers=[param[str | None]("Grafana-Token", grafana_token), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociateLicenseResponse],
            error_mapper=associate_license_error_mapper,
            request_options=request_options,
        )

    async def create_workspace(
        self,
        *,
        body: WorkspacesRequest | WorkspacesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWorkspaceResponse, CreateWorkspaceErrorBody]:
        """Creates a workspace. In a workspace, you can create Grafana dashboards and visualizations to analyze your
        metrics, logs, and traces. You don't have to build, package, or deploy any hardware to run the Grafana server.
        Don't use CreateWorkspace to modify an existing workspace. Instead, use UpdateWorkspace.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesRequest | WorkspacesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateWorkspaceResponse],
            error_mapper=create_workspace_error_mapper,
            request_options=request_options,
        )

    async def create_workspace_api_key(
        self,
        workspace_id: str,
        *,
        body: WorkspacesApikeysRequest | WorkspacesApikeysRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWorkspaceApiKeyResponse, CreateWorkspaceApiKeyErrorBody]:
        """Creates a Grafana API key for the workspace. This key can be used to authenticate requests sent to the
        workspace's HTTP API. See for available APIs and example requests. In workspaces compatible with Grafana version
        9 or above, use workspace service accounts instead of API keys. API keys will be removed in a future release.

        Args:
            workspace_id: The ID of the workspace to create an API key.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces/{workspaceId}/apikeys"),
            path_params=[param[str]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesApikeysRequest | WorkspacesApikeysRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateWorkspaceApiKeyResponse],
            error_mapper=create_workspace_api_key_error_mapper,
            request_options=request_options,
        )

    async def delete_workspace(
        self, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteWorkspaceResponse, DeleteWorkspaceErrorBody]:
        """Deletes an Amazon Managed Grafana workspace.

        Args:
            workspace_id: The ID of the workspace to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workspaces/{workspaceId}"),
            path_params=[param[str]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteWorkspaceResponse],
            error_mapper=delete_workspace_error_mapper,
            request_options=request_options,
        )

    async def delete_workspace_api_key(
        self, key_name: str, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteWorkspaceApiKeyResponse, DeleteWorkspaceApiKeyErrorBody]:
        """Deletes a Grafana API key for the workspace. In workspaces compatible with Grafana version 9 or above, use
        workspace service accounts instead of API keys. API keys will be removed in a future release.

        Args:
            key_name: The name of the API key to delete.
            workspace_id: The ID of the workspace to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workspaces/{workspaceId}/apikeys/{keyName}"),
            path_params=[param[str]("keyName", key_name), param[str]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteWorkspaceApiKeyResponse],
            error_mapper=delete_workspace_api_key_error_mapper,
            request_options=request_options,
        )

    async def describe_workspace(
        self, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeWorkspaceResponse, DescribeWorkspaceErrorBody]:
        """Displays information about one Amazon Managed Grafana workspace.

        Args:
            workspace_id: The ID of the workspace to display information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{workspaceId}"),
            path_params=[param[str]("workspaceId", workspace_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeWorkspaceResponse],
            error_mapper=describe_workspace_error_mapper,
            request_options=request_options,
        )

    async def describe_workspace_authentication(
        self, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeWorkspaceAuthenticationResponse, DescribeWorkspaceAuthenticationErrorBody]:
        """Displays information about the authentication methods used in one Amazon Managed Grafana workspace.

        Args:
            workspace_id: The ID of the workspace to return authentication information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{workspaceId}/authentication"),
            path_params=[param[str]("workspaceId", workspace_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeWorkspaceAuthenticationResponse],
            error_mapper=describe_workspace_authentication_error_mapper,
            request_options=request_options,
        )

    async def describe_workspace_configuration(
        self, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeWorkspaceConfigurationResponse, DescribeWorkspaceConfigurationErrorBody]:
        """Gets the current configuration string for the given workspace.

        Args:
            workspace_id: The ID of the workspace to get configuration information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{workspaceId}/configuration"),
            path_params=[param[str]("workspaceId", workspace_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeWorkspaceConfigurationResponse],
            error_mapper=describe_workspace_configuration_error_mapper,
            request_options=request_options,
        )

    async def disassociate_license(
        self, workspace_id: str, license_type: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DisassociateLicenseResponse, DisassociateLicenseErrorBody]:
        """Removes the Grafana Enterprise license from a workspace.

        Args:
            workspace_id: The ID of the workspace to remove the Grafana Enterprise license from.
            license_type: The type of license to remove from the workspace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workspaces/{workspaceId}/licenses/{licenseType}"),
            path_params=[param[str]("workspaceId", workspace_id), param[str]("licenseType", license_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DisassociateLicenseResponse],
            error_mapper=disassociate_license_error_mapper,
            request_options=request_options,
        )

    async def list_permissions(
        self,
        workspace_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        user_type: str | None = None,
        user_id: str | None = None,
        group_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPermissionsResponse, ListPermissionsErrorBody]:
        """Lists the users and groups who have the Grafana Admin and Editor roles in this workspace. If you use this
        operation without specifying userId or groupId, the operation returns the roles of all users and groups. If you
        specify a userId or a groupId, only the roles for that user or group are returned. If you do this, you can
        specify only one userId or one groupId.

        Args:
            workspace_id: The ID of the workspace to list permissions for. This parameter is required.
            max_results: The maximum number of results to include in the response.
            next_token: The token to use when requesting the next set of results. You received this token from a
                previous ListPermissions operation.
            user_type: (Optional) If you specify SSO_USER, then only the permissions of IAM Identity Center users are
                returned. If you specify SSO_GROUP, only the permissions of IAM Identity Center groups are returned.
            user_id: (Optional) Limits the results to only the user that matches this ID.
            group_id: (Optional) Limits the results to only the group that matches this ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{workspaceId}/permissions"),
            path_params=[param[str]("workspaceId", workspace_id)],
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("userType", user_type),
                param[str | None]("userId", user_id),
                param[str | None]("groupId", group_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPermissionsResponse],
            error_mapper=list_permissions_error_mapper,
            request_options=request_options,
        )

    async def list_workspaces(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkspacesResponse, ListWorkspacesErrorBody]:
        """Returns a list of Amazon Managed Grafana workspaces in the account, with some information about each
        workspace. For more complete information about one workspace, use DescribeWorkspace.

        Args:
            max_results: The maximum number of workspaces to include in the results.
            next_token: The token for the next set of workspaces to return. (You receive this token from a previous
                ListWorkspaces operation.)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWorkspacesResponse],
            error_mapper=list_workspaces_error_mapper,
            request_options=request_options,
        )

    async def update_permissions(
        self,
        workspace_id: str,
        *,
        body: WorkspacesPermissionsRequest | WorkspacesPermissionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePermissionsResponse, UpdatePermissionsErrorBody]:
        """Updates which users in a workspace have the Grafana Admin or Editor roles.

        Args:
            workspace_id: The ID of the workspace to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/workspaces/{workspaceId}/permissions"),
            path_params=[param[str]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesPermissionsRequest | WorkspacesPermissionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePermissionsResponse],
            error_mapper=update_permissions_error_mapper,
            request_options=request_options,
        )

    async def update_workspace(
        self,
        workspace_id: str,
        *,
        body: WorkspacesRequestUpdateWorkspace | WorkspacesRequestUpdateWorkspaceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateWorkspaceResponse, UpdateWorkspaceErrorBody]:
        """Modifies an existing Amazon Managed Grafana workspace. If you use this operation and omit any optional
        parameters, the existing values of those parameters are not changed. To modify the user authentication methods
        that the workspace uses, such as SAML or IAM Identity Center, use UpdateWorkspaceAuthentication. To modify which
        users in the workspace have the Admin and Editor Grafana roles, use UpdatePermissions.

        Args:
            workspace_id: The ID of the workspace to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/workspaces/{workspaceId}"),
            path_params=[param[str]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesRequestUpdateWorkspace | WorkspacesRequestUpdateWorkspaceDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateWorkspaceResponse],
            error_mapper=update_workspace_error_mapper,
            request_options=request_options,
        )

    async def update_workspace_authentication(
        self,
        workspace_id: str,
        *,
        body: WorkspacesAuthenticationRequest | WorkspacesAuthenticationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateWorkspaceAuthenticationResponse, UpdateWorkspaceAuthenticationErrorBody]:
        """Use this operation to define the identity provider (IdP) that this workspace authenticates users from, using
        SAML. You can also map SAML assertion attributes to workspace user information and define which groups in the
        assertion attribute are to have the Admin and Editor roles in the workspace. Changes to the authentication
        method for a workspace may take a few minutes to take effect.

        Args:
            workspace_id: The ID of the workspace to update the authentication for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces/{workspaceId}/authentication"),
            path_params=[param[str]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesAuthenticationRequest | WorkspacesAuthenticationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateWorkspaceAuthenticationResponse],
            error_mapper=update_workspace_authentication_error_mapper,
            request_options=request_options,
        )

    async def update_workspace_configuration(
        self,
        workspace_id: str,
        *,
        body: WorkspacesConfigurationRequest | WorkspacesConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateWorkspaceConfigurationErrorBody]:
        """Updates the configuration string for the given workspace

        Args:
            workspace_id: The ID of the workspace to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/workspaces/{workspaceId}/configuration"),
            path_params=[param[str]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesConfigurationRequest | WorkspacesConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_workspace_configuration_error_mapper,
            request_options=request_options,
        )
