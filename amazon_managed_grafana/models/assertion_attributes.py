from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssertionAttributes(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the attribute within the SAML assertion to use as the user full "friendly" names for SAML users."""

    login: Optional[str] = UNSET
    """The name of the attribute within the SAML assertion to use as the login names for SAML users."""

    email: Optional[str] = UNSET
    """The name of the attribute within the SAML assertion to use as the email names for SAML users."""

    groups: Optional[str] = UNSET
    """The name of the attribute within the SAML assertion to use as the user full "friendly" names for user groups."""

    role: Optional[str] = UNSET
    """The name of the attribute within the SAML assertion to use as the user roles."""

    org: Optional[str] = UNSET
    """The name of the attribute within the SAML assertion to use as the user full "friendly" names for the users'
    organizations."""


class AssertionAttributesDict(TypedDict):
    name: NotRequired[str]
    login: NotRequired[str]
    email: NotRequired[str]
    groups: NotRequired[str]
    role: NotRequired[str]
    org: NotRequired[str]
