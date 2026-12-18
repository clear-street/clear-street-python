# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

from .position_instruction_type import PositionInstructionType

__all__ = ["PositionInstructionSubmissionRequestParam"]


class PositionInstructionSubmissionRequestParam(TypedDict, total=False):
    """A position instruction to submit.

    Use `DELETE /accounts/{account_id}/positions/instructions/{instruction_id}`
    to cancel an outstanding instruction.
    """

    instruction_type: Required[PositionInstructionType]
    """The action to take."""

    instrument_id: Required[str]
    """Identifier of the options contract to act on. Unknown ids return 404."""

    quantity: Required[str]
    """Number of contracts to include in the instruction."""

    client_instruction_id: Optional[str]
    """
    Caller-supplied reference, echoed on the response; the server generates one when
    omitted. Not required to be unique and never used to address the instruction:
    cancel and look it up by the server-assigned `id`. Resubmitting an instruction
    that is still live for the same contract, instruction type and business day is
    rejected with `DUPLICATE_INSTRUCTION`, whose `existing_id` is the live
    instruction's `id`.
    """
