# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from ..._models import BaseModel
from .prediction_event_status import PredictionEventStatus
from .prediction_market_summary import PredictionMarketSummary
from .prediction_series_frequency import PredictionSeriesFrequency

__all__ = ["PredictionEvent"]


class PredictionEvent(BaseModel):
    """A prediction market event: a set of related markets that resolve together."""

    categories: List[str]
    """Distinct categories of the event's listable markets, sorted alphabetically."""

    code: str
    """Event code."""

    tags: List[str]
    """Tags of the event's series, as the venue spells them.

    They are finer-grained than `categories`. Empty when the series has none.
    """

    close_at: Optional[datetime] = None
    """
    Latest close time of the event's listable markets, the time `close_at.*` and
    `sort_by=close_at` use. Absent when none has one.
    """

    event_at: Optional[datetime] = None
    """The date the event happens, the time `event_at.*` and `sort_by=event_at` use.

    It is not `close_at`: a market can stop trading before or after the day its
    event takes place. Absent when the venue gives no date.
    """

    event_period: Optional[str] = None
    """
    The span the event covers, such as `week`, as the venue reports it. Absent when
    the venue gives none.
    """

    featured_image_url: Optional[str] = None
    """Featured image of the event. Absent when Kalshi has none."""

    frequency: Optional[PredictionSeriesFrequency] = None
    """How often a prediction market series recurs."""

    image_url: Optional[str] = None
    """Image of the series the event belongs to. Absent when Kalshi has none."""

    league: Optional[str] = None
    """The league the event is part of. Absent when the event has none."""

    market_type: Optional[str] = None
    """The event's market type, such as `Game` or `Future`.

    It can be the singular of the `market_types` value that matched it: `Game` for
    `Games`. Absent when the event has none.
    """

    markets: Optional[List[PredictionMarketSummary]] = None
    """Every market of the event in any status, ordered by symbol.

    Present only when `include_markets` is `true`.
    """

    open_at: Optional[datetime] = None
    """
    Earliest open time of the event's listable markets, the time `open_at.*` and
    `sort_by=open_at` use. Absent when none has one.
    """

    status: Optional[PredictionEventStatus] = None
    """The lifecycle `statuses` keeps the event under, judged over all of its markets.

    Absent when no value keeps it, such as for an event awaiting settlement.
    """

    title: Optional[str] = None
    """The question of the event's first listable market, by symbol."""

    volume: Optional[str] = None
    """Sum of stored lifetime trade volumes for the event's markets in the listing.

    A lookup by `event_codes`, a listing with `include_settled=true`, or a listing
    that requests `UPCOMING` or `SETTLED` in `statuses` can include markets of every
    status. Other listings count only currently listable markets. Markets that stop
    being refreshed contribute while their stats are retained. By default, stats are
    eligible for pruning seven days after the last refresh, so the total can
    decrease. Absent when no counted market has a stored volume.
    """

    volume_24h: Optional[str] = None
    """
    Contracts traded in the last 24 hours across the event's markets in the listing,
    summed. Absent when no market has a stored value.
    """
