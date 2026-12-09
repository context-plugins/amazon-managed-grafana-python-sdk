from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WorkspacesServiceaccountsTokensRequest(SdkBaseModel):
    name: str
    """A name for the token to create."""

    seconds_to_live: int = Field(alias="secondsToLive")
    """Sets how long the token will be valid, in seconds. You can set the time up to 30 days in the future."""


class WorkspacesServiceaccountsTokensRequestDict(TypedDict):
    name: str
    seconds_to_live: int
