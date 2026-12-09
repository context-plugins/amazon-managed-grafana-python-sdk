from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .update_error import UpdateError, UpdateErrorDict


class UpdatePermissionsResponse(SdkBaseModel):
    errors: list[UpdateError]
    """An array of structures that contain the errors from the operation, if any."""


class UpdatePermissionsResponseDict(TypedDict):
    errors: list[UpdateErrorDict]
