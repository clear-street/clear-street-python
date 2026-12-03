# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List

from ..._models import BaseModel

__all__ = ["OcoResponse"]


class OcoResponse(BaseModel):
    """One-cancels-other (OCO) order response."""

    oco: List["ContingentOrderResponse"]
    """The linked orders."""


from .contingent_order_response import ContingentOrderResponse
