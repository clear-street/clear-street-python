# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Required, TypedDict

from .request_order_type import RequestOrderType
from .request_time_in_force import RequestTimeInForce
from .new_order_multileg_leg_request_param import NewOrderMultilegLegRequestParam

__all__ = ["NewOrderMultilegRequestParam"]


class NewOrderMultilegRequestParam(TypedDict, total=False):
    """Request to submit a new multileg order strategy."""

    legs: Required[Iterable[NewOrderMultilegLegRequestParam]]
    """Legs that compose the strategy."""

    order_type: Required[RequestOrderType]
    """Type of order (currently MARKET or LIMIT for multileg strategy submission)"""

    time_in_force: Required[RequestTimeInForce]
    """Time in force"""

    id: Optional[str]
    """Optional client-provided unique ID (idempotency).

    Required to be unique per account.
    """

    limit_price: Optional[str]
    """Strategy price, required for LIMIT orders."""

    quantity: str
    """Optional strategy-level quantity. Multiplies leg quantities. Defaults to 1."""
