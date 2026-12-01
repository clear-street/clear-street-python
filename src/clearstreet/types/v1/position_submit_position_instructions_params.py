# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

from .position_instruction_submission_request_param import PositionInstructionSubmissionRequestParam

__all__ = ["PositionSubmitPositionInstructionsParams"]


class PositionSubmitPositionInstructionsParams(TypedDict, total=False):
    instructions: Required[Iterable[PositionInstructionSubmissionRequestParam]]
