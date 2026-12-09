from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdpMetadata(SdkBaseModel):
    """Exactly one member is set."""

    url: Optional[str] = UNSET
    """The URL of the location containing the IdP metadata."""

    xml: Optional[str] = UNSET
    """The full IdP metadata, in XML format."""


class IdpMetadataDict(TypedDict):
    url: NotRequired[str]
    xml: NotRequired[str]
