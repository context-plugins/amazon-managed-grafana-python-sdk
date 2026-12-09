from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .update_instruction import UpdateInstruction, UpdateInstructionDict


class WorkspacesPermissionsRequest(SdkBaseModel):
    update_instruction_batch: list[UpdateInstruction] = Field(alias="updateInstructionBatch")
    """An array of structures that contain the permission updates to make."""


class WorkspacesPermissionsRequestDict(TypedDict):
    update_instruction_batch: list[UpdateInstructionDict]
