# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel
from .prefill_new_multileg_order_request import PrefillNewMultilegOrderRequest

__all__ = ["PrefillNewMultilegOrderAction"]


class PrefillNewMultilegOrderAction(BaseModel):
    """Multileg strategy prefill action."""

    orders: List[PrefillNewMultilegOrderRequest]
    """Multileg orders to prefill using the same shape accepted by the orders API."""
