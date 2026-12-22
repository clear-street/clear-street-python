# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Required, TypedDict

from .request_order_type import RequestOrderType
from .request_time_in_force import RequestTimeInForce
from .new_order_multileg_leg_request_param import NewOrderMultilegLegRequestParam

__all__ = ["NewOrderMultilegRequestParam"]


class NewOrderMultilegRequestParam(TypedDict, total=False):
    """
    Request to submit a new multileg order strategy.
    Replace the example option symbols with contracts available to trade.
    """

    legs: Required[Iterable[NewOrderMultilegLegRequestParam]]
    """Legs that compose the strategy.

    A strategy has 2 to 4 legs on one underlier and must form a supported strategy.
    """

    order_type: Required[RequestOrderType]
    """Type of order. A multileg order accepts `MARKET` or `LIMIT` only."""

    time_in_force: Required[RequestTimeInForce]
    """Time in force.

    `MARKET` orders require `DAY`. `LIMIT` orders accept `DAY` or
    `GOOD_TILL_CANCEL`.
    """

    id: Optional[str]
    """Optional client-provided unique ID (idempotency).

    Required to be unique per account.
    """

    limit_price: Optional[str]
    """Net price per strategy unit.

    Required for `LIMIT` orders. A positive price is a debit, a negative price is a
    credit, and zero is allowed.
    """

    quantity: str
    """Number of strategy units to trade.

    The quantity of each leg is `quantity` multiplied by the leg's `ratio`. Defaults
    to 1.
    """
