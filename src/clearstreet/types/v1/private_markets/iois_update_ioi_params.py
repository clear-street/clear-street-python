# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

from .nda_acceptance_request_param import NdaAcceptanceRequestParam

__all__ = ["IoisUpdateIoiParams"]


class IoisUpdateIoiParams(TypedDict, total=False):
    account_id: Required[int]

    notional_amount: Required[str]

    nda_acceptance: Optional[NdaAcceptanceRequestParam]
    """
    Required when the SPV's current NDA version is newer than the IOI's latest
    acceptance. Irrelevant acceptances are rejected.
    """
