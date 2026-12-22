# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel
from .request_order_type import RequestOrderType
from .request_time_in_force import RequestTimeInForce
from .new_order_multileg_leg_request import NewOrderMultilegLegRequest

__all__ = ["PrefillNewMultilegOrderRequest"]


class PrefillNewMultilegOrderRequest(BaseModel):
    """
    Request to submit a new multileg order strategy.
    Replace the example option symbols with contracts available to trade.
    """

    legs: List[NewOrderMultilegLegRequest]
    """Legs that compose the strategy.

    A strategy has 2 to 4 legs on one underlier and must form a supported strategy.
    """

    order_type: RequestOrderType
    """Type of order. A multileg order accepts `MARKET` or `LIMIT` only."""

    time_in_force: RequestTimeInForce
    """Time in force.

    `MARKET` orders require `DAY`. `LIMIT` orders accept `DAY` or
    `GOOD_TILL_CANCEL`.
    """

    id: Optional[str] = None
    """Optional client-provided unique ID (idempotency).

    Required to be unique per account.
    """

    item_id: Optional[str] = None
    """Interaction-tracking identity.

    Absent on messages created before tracking. When a null/undefined value is
    observed, it indicates that there is no available data.
    """

    limit_price: Optional[str] = None
    """Net price per strategy unit.

    Required for `LIMIT` orders. A positive price is a debit, a negative price is a
    credit, and zero is allowed.
    """

    quantity: Optional[str] = None
    """Number of strategy units to trade.

    The quantity of each leg is `quantity` multiplied by the leg's `ratio`. Defaults
    to 1.
    """
