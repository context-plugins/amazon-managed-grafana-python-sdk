from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRequest(SdkBaseModel):
    tags: dict[str, str]
    """The list of tag keys and values to associate with the resource. You can associate tag keys only, tags (key and
    values) only or a combination of tag keys and tags."""


class TagsRequestDict(TypedDict):
    tags: dict[str, str]
