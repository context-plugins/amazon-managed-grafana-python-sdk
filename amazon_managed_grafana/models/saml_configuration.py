from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assertion_attributes import AssertionAttributes, AssertionAttributesDict
from .idp_metadata import IdpMetadata, IdpMetadataDict
from .role_values import RoleValues, RoleValuesDict


class SamlConfiguration(SdkBaseModel):
    idp_metadata: IdpMetadata = Field(alias="idpMetadata")
    """Exactly one member is set."""

    assertion_attributes: Optional[AssertionAttributes] = Field(default=UNSET, alias="assertionAttributes")
    role_values: Optional[RoleValues] = Field(default=UNSET, alias="roleValues")
    allowed_organizations: Optional[list[str]] = Field(default=UNSET, alias="allowedOrganizations")
    """Lists which organizations defined in the SAML assertion are allowed to use the Amazon Managed Grafana workspace.
    If this is empty, all organizations in the assertion attribute have access."""

    login_validity_duration: Optional[int] = Field(default=UNSET, alias="loginValidityDuration")
    """How long a sign-on session by a SAML user is valid, before the user has to sign on again."""


class SamlConfigurationDict(TypedDict):
    idp_metadata: IdpMetadataDict
    assertion_attributes: NotRequired[AssertionAttributesDict]
    role_values: NotRequired[RoleValuesDict]
    allowed_organizations: NotRequired[list[str]]
    login_validity_duration: NotRequired[int]
