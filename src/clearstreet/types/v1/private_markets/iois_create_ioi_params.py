# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

from .nda_acceptance_request_param import NdaAcceptanceRequestParam

__all__ = ["IoisCreateIoiParams"]


class IoisCreateIoiParams(TypedDict, total=False):
    account_id: Required[int]

    notional_amount: Required[str]

    offering_id: Required[str]

    nda_acceptance: Optional[NdaAcceptanceRequestParam]
    """Required only when the offering's attached SPV has an NDA agreement."""
