# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .fees import Fees
from .side import Side
from ..._models import BaseModel
from .order_leg import OrderLeg
from .order_type import OrderType
from .order_status import OrderStatus
from .time_in_force import TimeInForce
from ..security_type import SecurityType
from .event_contract_order import EventContractOrder
from .trailing_offset_type import TrailingOffsetType
from .request_position_effect import RequestPositionEffect

__all__ = ["Order", "Strategy"]


class Strategy(BaseModel):
    """The execution strategy the order was submitted with, if any."""

    type: Literal["SOR", "VWAP", "TWAP", "DMA"]
    """Execution strategy type."""

    destination: Optional[str] = None
    """Venue code the order is routed to. DMA only."""

    end_at: Optional[datetime] = None
    """UTC timestamp (RFC 3339) at which execution ends."""

    start_at: Optional[datetime] = None
    """UTC timestamp (RFC 3339) at which execution begins."""

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, object] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> object: ...
    else:
        __pydantic_extra__: Dict[str, object]


class Order(BaseModel):
    """A trading order with its current state and execution details.

    This is the unified API representation of an order across its lifecycle,
    combining data from execution reports, order status queries, and parent/child tracking.
    """

    id: str
    """Engine-assigned unique identifier for this order (UUID)."""

    account_id: int
    """Account placing the order"""

    client_order_id: str
    """Client-provided identifier echoed back."""

    created_at: datetime
    """Timestamp when order was created (UTC)"""

    filled_quantity: str
    """Cumulative filled quantity"""

    leaves_quantity: str
    """Remaining unfilled quantity"""

    order_type: OrderType
    """Type of order (MARKET, LIMIT, etc.)"""

    quantity: str
    """Total order quantity. For a multileg order, the number of strategy units."""

    side: Side
    """Side of the order (BUY or SELL).

    Always `BUY` for a multileg order; each leg reports its own side in `legs[]`.
    """

    status: OrderStatus
    """Current status of the order"""

    time_in_force: TimeInForce
    """Time in force instruction"""

    updated_at: datetime
    """Timestamp of the most recent update (UTC)"""

    venue: str
    """
    Where the order is routed: the `destination` MIC for a `DMA` order, or `ALGO`
    for any other strategy, including the default `SOR`, where Clear Street chooses
    the venue. Each execution's `venue` reports where that fill took place.
    """

    average_fill_price: Optional[str] = None
    """Average fill price across all executions.

    For multileg orders this is the venue's strategy-level average when reported,
    else the signed net package price derived from the leg averages: net debit
    positive, net credit negative, zero possible. When a null/undefined value is
    observed, it indicates that there is no available data.
    """

    contingent_order: Optional["ContingentOrderResponse"] = None
    """A submitted order, as returned in response to an order request."""

    details: Optional[List[str]] = None
    """Contains execution, rejection or cancellation details, if any"""

    event_contract_view: Optional[EventContractOrder] = None
    """
    Effective action from the recorded order classification, with prices for the
    displayed outcome. NO prices are the cached payout minus the corresponding YES
    price. The payout defaults to $1 when unavailable from the instrument cache.
    Existing top-level side and prices retain their YES-based meaning.
    """

    expires_at: Optional[datetime] = None
    """Timestamp when the order will expire (UTC).

    Present when time_in_force is GOOD_TILL_DATE. When a null/undefined value is
    observed, it indicates it does not apply.
    """

    extended_hours: Optional[bool] = None
    """Whether the order is eligible for extended-hours trading."""

    fees: Optional[Fees] = None
    """Fees charged to the account, broken out by kind.

    Amounts are in the instrument's currency, at the full precision the venue
    reports. Statements round each fill's fee to the cent, so they can differ by a
    fraction of a cent. A positive amount is charged to the account; a negative
    amount is a rebate. New kinds of fee are added as new optional fields, and
    `total` always includes them.
    """

    instrument_id: Optional[str] = None
    """Instrument identifier for the traded instrument.

    `null` when the order is a multileg strategy whose legs are reported
    individually in `legs[]`. When a null/undefined value is observed, it indicates
    it does not apply.
    """

    instrument_name: Optional[str] = None
    """Full name of the instrument.

    `null` for options, for a multileg strategy whose legs are reported individually
    in `legs[]`, or when the name is unavailable. When a null/undefined value is
    observed, it indicates it does not apply.
    """

    instrument_type: Optional[SecurityType] = None
    """Type of security.

    `null` when the order is a multileg strategy whose legs are reported
    individually in `legs[]`. When a null/undefined value is observed, it indicates
    it does not apply.
    """

    legs: Optional[List[OrderLeg]] = None
    """Individual legs of a multileg strategy order. Omitted for single-leg orders."""

    limit_offset: Optional[str] = None
    """
    Limit offset for trailing stop-limit orders (signed) When a null/undefined value
    is observed, it indicates it does not apply.
    """

    limit_price: Optional[str] = None
    """
    Limit price (for LIMIT and STOP_LIMIT orders) When a null/undefined value is
    observed, it indicates it does not apply.
    """

    position_effect: Optional[RequestPositionEffect] = None
    """
    Whether the order opens or closes a position, as determined when the order was
    accepted. A `SELL` that opens a position is a short sale; a `BUY` that closes
    one covers a short. `null` for a multileg order, whose legs report their own
    `position_effect`. When a null/undefined value is observed, it indicates it does
    not apply.
    """

    releases_at: Optional[datetime] = None
    """
    Scheduled release time for orders awaiting release. When a null/undefined value
    is observed, it indicates it does not apply.
    """

    stop_price: Optional[str] = None
    """
    Stop price (for STOP and STOP_LIMIT orders) When a null/undefined value is
    observed, it indicates it does not apply.
    """

    strategy: Optional[Strategy] = None
    """The execution strategy the order was submitted with, if any."""

    symbol: Optional[str] = None
    """Trading symbol.

    `null` when the order is a multileg strategy whose legs are reported
    individually in `legs[]`. When a null/undefined value is observed, it indicates
    it does not apply.
    """

    trailing_limit_px: Optional[str] = None
    """
    Current trailing limit price computed by the trailing strategy When a
    null/undefined value is observed, it indicates it does not apply.
    """

    trailing_offset: Optional[str] = None
    """
    Trailing offset amount for trailing orders When a null/undefined value is
    observed, it indicates it does not apply.
    """

    trailing_offset_type: Optional[TrailingOffsetType] = None
    """
    Trailing offset type for trailing orders When a null/undefined value is
    observed, it indicates it does not apply.
    """

    trailing_stop_px: Optional[str] = None
    """
    Current trailing stop price computed by the trailing strategy When a
    null/undefined value is observed, it indicates it does not apply.
    """

    trailing_watermark_px: Optional[str] = None
    """Trailing watermark price for trailing orders.

    Strategy-computed, so it is absent on the order-submission acknowledgement and
    only appears once fetched via the order fetch or list endpoints. When a
    null/undefined value is observed, it indicates it does not apply.
    """

    trailing_watermark_ts: Optional[datetime] = None
    """Trailing watermark timestamp for trailing orders.

    Strategy-computed, so it is absent on the order-submission acknowledgement and
    only appears once fetched via the order fetch or list endpoints. When a
    null/undefined value is observed, it indicates it does not apply.
    """

    underlying_instrument_id: Optional[str] = None
    """Instrument ID of the option's underlying instrument.

    Populated only for options orders. A `null` means one of three things: the order
    is not an option, so the field does not apply; the order is an option whose
    underlier has not yet been resolved; or the order is a multileg strategy, whose
    legs report their own underliers in `legs[]`. When a null/undefined value is
    observed, it indicates it does not apply.
    """

    underlying_instrument_type: Optional[SecurityType] = None
    """
    Type of the underlying instrument, alongside `underlying_instrument_id`. When a
    null/undefined value is observed, it indicates it does not apply.
    """


from .contingent_order_response import ContingentOrderResponse
