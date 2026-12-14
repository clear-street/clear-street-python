# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from ..._models import BaseModel
from .payout_type import PayoutType
from .strike_type import StrikeType
from .prediction_market_status import PredictionMarketStatus
from .prediction_market_outcome import PredictionMarketOutcome

__all__ = ["PredictionMarket"]


class PredictionMarket(BaseModel):
    """A prediction market."""

    id: str
    """Instrument id of the market."""

    can_close_early: bool
    """Whether the market may close before `close_at`."""

    categories: List[str]
    """Categories of the market."""

    event_code: str
    """Code of the event the market belongs to."""

    is_liquidation_only: bool
    """Whether only orders that reduce a position are accepted."""

    is_tradable: bool
    """Whether the market accepts orders now."""

    restrictions: List[str]
    """Trading restrictions of the market."""

    series_code: str
    """Code of the series the market belongs to."""

    status: PredictionMarketStatus
    """Current status of the market."""

    symbol: str
    """Market ticker."""

    cap_strike: Optional[str] = None
    """Highest settlement value that resolves YES, for range markets.

    Absent when the market has none or no value is stored. Present once the market
    has been read while open (about every 2 minutes) and for a while after it
    closes; absent otherwise.
    """

    close_at: Optional[datetime] = None
    """When trading is scheduled to close."""

    color_code: Optional[str] = None
    """Color of the market for charts and labels, passed through as Kalshi sends it.

    Absent when Kalshi has none.
    """

    contract_terms_url: Optional[str] = None
    """Link to the contract terms document."""

    early_close_condition: Optional[str] = None
    """Condition under which the market closes early."""

    expected_settlement_at: Optional[datetime] = None
    """When settlement is expected after the market closes."""

    floor_strike: Optional[str] = None
    """Lowest settlement value that resolves YES, for threshold and range markets.

    Absent when the market has none or no value is stored. Present once the market
    has been read while open (about every 2 minutes) and for a while after it
    closes; absent otherwise.
    """

    full_title: Optional[str] = None
    """Full title of the market, event and market together."""

    image_url: Optional[str] = None
    """Image of the market. Absent when Kalshi has none."""

    last_price: Optional[str] = None
    """Last traded price of the YES side, in dollars per contract.

    `0` when the market has never traded. Absent when no value is stored.
    """

    open_at: Optional[datetime] = None
    """When trading opens."""

    outcome: Optional[PredictionMarketOutcome] = None
    """Winning side.

    Set only when `status` is `SETTLED` and the market resolved `YES` or `NO`.
    Absent otherwise, including for voided and scalar markets.
    """

    payout_type: Optional[PayoutType] = None
    """
    How the market pays out: `binary` pays $1 or $0 per contract, `scalar` pays a
    value in between. Present once the market has been read while open (about every
    2 minutes) and for a while after it closes; absent otherwise.
    """

    predicate: Optional[str] = None
    """The question the market resolves."""

    previous_price: Optional[str] = None
    """Price of the YES side a day ago, in dollars per contract.

    Absent when no value is stored.
    """

    rules_primary: Optional[str] = None
    """Primary rules of the market."""

    rules_secondary: Optional[str] = None
    """Secondary rules of the market."""

    settlement_price: Optional[str] = None
    """Settlement value of the YES side, in dollars per contract.

    Set only when `status` is `SETTLED`, and absent otherwise.
    """

    stats_updated_at: Optional[datetime] = None
    """When the volume, price and strike values were last refreshed.

    Absent when the market has no stored values.
    """

    strike_type: Optional[StrikeType] = None
    """
    How to read `floor_strike` and `cap_strike`. Present once the market has been
    read while open (about every 2 minutes) and for a while after it closes; absent
    otherwise.
    """

    title: Optional[str] = None
    """Short title of the market, for example the name of the candidate."""

    volume: Optional[str] = None
    """Contracts traded over the market's lifetime. Absent when no value is stored."""

    volume_24h: Optional[str] = None
    """Contracts traded in the last 24 hours. Absent when no value is stored."""
