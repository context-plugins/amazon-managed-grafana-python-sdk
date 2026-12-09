from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .authentication_description import AuthenticationDescription, AuthenticationDescriptionDict


class UpdateWorkspaceAuthenticationResponse(SdkBaseModel):
    authentication: AuthenticationDescription


class UpdateWorkspaceAuthenticationResponseDict(TypedDict):
    authentication: AuthenticationDescriptionDict
