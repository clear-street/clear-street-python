# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ..._models import BaseModel

__all__ = ["OtoResponse"]


class OtoResponse(BaseModel):
    """One-triggers-other (OTO) order response."""

    triggered: "ContingentOrderResponse"
    """The order submitted when the triggering order fills."""

    triggering: "ContingentOrderResponse"
    """The order that, once filled, triggers the second order."""


from .contingent_order_response import ContingentOrderResponse
