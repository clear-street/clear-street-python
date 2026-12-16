# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from typing_extensions import Annotated, TypedDict

from ..._types import SequenceNotStr, Base64FileInput
from ..._utils import PropertyInfo
from .all_events_event_type import AllEventsEventType
from .instrument_id_or_symbol import InstrumentIDOrSymbol

__all__ = ["InstrumentDataGetAllInstrumentEventsParams", "MarketCap"]


class InstrumentDataGetAllInstrumentEventsParams(TypedDict, total=False):
    event_types: List[AllEventsEventType]
    """Filter by event type(s).

    Comma-delimited list. Example: `event_types=EARNINGS,IPO`.
    """

    from_date: str
    """The start date for the query range, inclusive (YYYY-MM-DD)."""

    instrument_ids: SequenceNotStr[InstrumentIDOrSymbol]
    """Filter by instrument.

    Comma-separated instrument IDs (UUID) or symbols (equity tickers or OSI option
    symbols). Example: `instrument_ids=550e8400-e29b-41d4-a716-446655440000,AAPL`.
    """

    market_cap: MarketCap

    page_size: int
    """The number of items to return per page.

    Only used when page_token is not provided. A value of 0 is rejected; a value
    above the maximum is treated as the maximum.
    """

    page_token: Annotated[Union[str, Base64FileInput], PropertyInfo(format="base64")]
    """Token for retrieving the next or previous page of results.

    Contains encoded pagination state; when provided, page_size is ignored.
    """

    to_date: str
    """The end date for the query range, inclusive (YYYY-MM-DD)."""


class MarketCap(TypedDict, total=False):
    gt: float
    """
    Return only rows where the instrument's current market cap in USD is strictly
    greater than the given value. Events for instruments with no market cap are
    excluded. Market cap is refreshed from fundamentals, not live. Send a plain
    non-negative number (no scientific notation). See
    [Range filters](https://docs.clearstreet.com/guides/api-fundamentals#range-filters)
    for combining bounds. Returns 400 if the resulting range is inverted.
    """

    gte: float
    """
    Return only rows where the instrument's current market cap in USD is greater
    than or equal to the given value. Events for instruments with no market cap are
    excluded. Market cap is refreshed from fundamentals, not live. Send a plain
    non-negative number (no scientific notation). See
    [Range filters](https://docs.clearstreet.com/guides/api-fundamentals#range-filters)
    for combining bounds. Returns 400 if the resulting range is inverted.
    """

    lt: float
    """
    Return only rows where the instrument's current market cap in USD is strictly
    less than the given value. Events for instruments with no market cap are
    excluded. Market cap is refreshed from fundamentals, not live. Send a plain
    non-negative number (no scientific notation). See
    [Range filters](https://docs.clearstreet.com/guides/api-fundamentals#range-filters)
    for combining bounds. Returns 400 if the resulting range is inverted.
    """

    lte: float
    """
    Return only rows where the instrument's current market cap in USD is less than
    or equal to the given value. Events for instruments with no market cap are
    excluded. Market cap is refreshed from fundamentals, not live. Send a plain
    non-negative number (no scientific notation). See
    [Range filters](https://docs.clearstreet.com/guides/api-fundamentals#range-filters)
    for combining bounds. Returns 400 if the resulting range is inverted.
    """
