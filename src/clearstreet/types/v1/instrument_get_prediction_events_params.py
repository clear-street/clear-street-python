# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from typing_extensions import Literal, Annotated, TypedDict

from ..._types import SequenceNotStr, Base64FileInput
from ..._utils import PropertyInfo
from .prediction_series_frequency import PredictionSeriesFrequency

__all__ = ["InstrumentGetPredictionEventsParams", "CloseAt", "EventAt", "OpenAt"]


class InstrumentGetPredictionEventsParams(TypedDict, total=False):
    categories: SequenceNotStr[str]
    """Comma-separated categories.

    Keeps events with a listable market in any of them, ignoring case. An empty
    value is the same as omitting it.
    """

    close_at: CloseAt

    event_at: EventAt

    event_codes: SequenceNotStr[str]
    """Comma-separated event codes, 1-100.

    Matches case-insensitively. Looks up events in any status. The other filters
    still apply. Unknown codes are reported in uppercase with `207`, or `404` when
    none exist. An empty value returns `400`. Mutually exclusive with `market_ids`.
    """

    frequencies: List[PredictionSeriesFrequency]
    """
    > **Alpha** — this parameter is experimental and may change or be removed at any
    > time.

    Comma-separated series frequencies: `FIFTEEN_MIN`, `HOURLY`, `DAILY`, `WEEKLY`,
    `MONTHLY`, `QUARTERLY`, `ANNUAL`, `ONE_OFF`, `CUSTOM`. Keeps events matching any
    listed frequency, ignoring case. Unrecognized values are ignored. A supplied
    list with no recognized values matches no events.
    """

    include_markets: bool
    """Embed a summary of every market of each event, in any status. Default false."""

    include_settled: bool
    """Also list settled and expired events, not only events with a listable market.

    Every market then counts as listable for the other filters, `title`,
    `categories`, and the open and close times. Default false. With `event_codes`,
    every market counts regardless of this setting.
    """

    leagues: SequenceNotStr[str]
    """Comma-separated leagues.

    Keeps events of any of them, ignoring case. An empty value is the same as
    omitting it.
    """

    market_ids: SequenceNotStr[str]
    """Comma-separated market ids (UUID) or tickers, 1-100.

    Keeps events of those markets, in any status; the other filters still apply. Ids
    that match no market are reported: `207`, or `404` when none match. An empty
    value returns `400`. Mutually exclusive with `event_codes`.
    """

    market_types: SequenceNotStr[str]
    """Comma-separated market types, such as `Games` or `Futures`.

    Keeps events with any of them, ignoring case. A value that ends in `s` also
    matches without it: `Games` matches the market type `Game`. An empty value is
    the same as omitting it.
    """

    min_volume_24h: str
    """
    Keeps events whose markets in the listing traded at least this many contracts in
    the last 24 hours, summed. Events with no stored volume are dropped. Must not be
    negative.
    """

    open_at: OpenAt

    page_size: int
    """The number of items to return per page.

    Only used when page_token is not provided. A value of 0 is rejected; a value
    above the maximum is treated as the maximum.
    """

    page_token: Annotated[Union[str, Base64FileInput], PropertyInfo(format="base64")]
    """Token for retrieving the next or previous page of results.

    Contains encoded pagination state; when provided, page_size is ignored.
    """

    search: str
    """
    Keeps events whose code, series code, or a market's question or title contains
    every word, matched by prefix and English stem, ignoring case. Searches listable
    events by default. A word of four or more letters that matches nothing is
    replaced by up to three close spellings. Without `sort_by`, orders by relevance,
    closest spellings first.
    """

    series_codes: SequenceNotStr[str]
    """Comma-separated series codes.

    Keeps events of those series, ignoring case. An empty value is the same as
    omitting it.
    """

    sort_by: Literal["OPEN_AT", "CLOSE_AT", "EVENT_AT", "VOLUME", "VOLUME_24H", "PRICE_MOVE_24H"]
    """Sort key.

    Defaults to relevance when `search` is set, else the event code. Events with no
    value for a volume or move key come last in both directions. Ties break on event
    code ascending.
    """

    sort_direction: Literal["ASC", "DESC"]
    """Sort direction. Defaults to ascending. Ignored when sorting by relevance."""

    statuses: List[Literal["ACTIVE", "UPCOMING", "SETTLED"]]
    """
    Comma-separated lifecycle statuses to keep: `ACTIVE` (a market is open),
    `UPCOMING` (every market opens in the future, not all settled), `SETTLED` (every
    market is settled). Keeps events matching any listed status, judged over all of
    an event's markets; an event's `status` is the value it matches. Listing
    `UPCOMING` or `SETTLED` counts every market of an event, as `include_settled`
    does. Unrecognized values are ignored. An empty value is the same as omitting
    it.
    """

    tags: SequenceNotStr[str]
    """Comma-separated tags.

    Keeps events with any of them, ignoring case. An empty value is the same as
    omitting it.
    """


class CloseAt(TypedDict, total=False):
    gt: str
    """Return only rows where `close_at` is strictly after the given value.

    A bare `YYYY-MM-DD` date expands to the end of that day (UTC), so this matches
    from the start of the following day. See
    [Range filters](https://docs.clearstreet.com/guides/api-fundamentals#range-filters)
    for accepted formats, bare-date expansion, and combining bounds. Returns 400 if
    the resulting range is inverted.
    """

    gte: str
    """Return only rows where `close_at` is on or after the given value.

    A bare `YYYY-MM-DD` date expands to the start of that day (UTC). See
    [Range filters](https://docs.clearstreet.com/guides/api-fundamentals#range-filters)
    for accepted formats, bare-date expansion, and combining bounds. Returns 400 if
    the resulting range is inverted.
    """

    lt: str
    """Return only rows where `close_at` is strictly before the given value.

    A bare `YYYY-MM-DD` date expands to the start of that day (UTC). See
    [Range filters](https://docs.clearstreet.com/guides/api-fundamentals#range-filters)
    for accepted formats, bare-date expansion, and combining bounds. Returns 400 if
    the resulting range is inverted.
    """

    lte: str
    """Return only rows where `close_at` is on or before the given value.

    A bare `YYYY-MM-DD` date expands to the end of that day (UTC), so this matches
    through the end of that day. See
    [Range filters](https://docs.clearstreet.com/guides/api-fundamentals#range-filters)
    for accepted formats, bare-date expansion, and combining bounds. Returns 400 if
    the resulting range is inverted.
    """


class EventAt(TypedDict, total=False):
    gt: str
    """Return only rows where `event_at` is strictly after the given value.

    A bare `YYYY-MM-DD` date expands to the end of that day (UTC), so this matches
    from the start of the following day. See
    [Range filters](https://docs.clearstreet.com/guides/api-fundamentals#range-filters)
    for accepted formats, bare-date expansion, and combining bounds. Returns 400 if
    the resulting range is inverted.
    """

    gte: str
    """Return only rows where `event_at` is on or after the given value.

    A bare `YYYY-MM-DD` date expands to the start of that day (UTC). See
    [Range filters](https://docs.clearstreet.com/guides/api-fundamentals#range-filters)
    for accepted formats, bare-date expansion, and combining bounds. Returns 400 if
    the resulting range is inverted.
    """

    lt: str
    """Return only rows where `event_at` is strictly before the given value.

    A bare `YYYY-MM-DD` date expands to the start of that day (UTC). See
    [Range filters](https://docs.clearstreet.com/guides/api-fundamentals#range-filters)
    for accepted formats, bare-date expansion, and combining bounds. Returns 400 if
    the resulting range is inverted.
    """

    lte: str
    """Return only rows where `event_at` is on or before the given value.

    A bare `YYYY-MM-DD` date expands to the end of that day (UTC), so this matches
    through the end of that day. See
    [Range filters](https://docs.clearstreet.com/guides/api-fundamentals#range-filters)
    for accepted formats, bare-date expansion, and combining bounds. Returns 400 if
    the resulting range is inverted.
    """


class OpenAt(TypedDict, total=False):
    gt: str
    """Return only rows where `open_at` is strictly after the given value.

    A bare `YYYY-MM-DD` date expands to the end of that day (UTC), so this matches
    from the start of the following day. See
    [Range filters](https://docs.clearstreet.com/guides/api-fundamentals#range-filters)
    for accepted formats, bare-date expansion, and combining bounds. Returns 400 if
    the resulting range is inverted.
    """

    gte: str
    """Return only rows where `open_at` is on or after the given value.

    A bare `YYYY-MM-DD` date expands to the start of that day (UTC). See
    [Range filters](https://docs.clearstreet.com/guides/api-fundamentals#range-filters)
    for accepted formats, bare-date expansion, and combining bounds. Returns 400 if
    the resulting range is inverted.
    """

    lt: str
    """Return only rows where `open_at` is strictly before the given value.

    A bare `YYYY-MM-DD` date expands to the start of that day (UTC). See
    [Range filters](https://docs.clearstreet.com/guides/api-fundamentals#range-filters)
    for accepted formats, bare-date expansion, and combining bounds. Returns 400 if
    the resulting range is inverted.
    """

    lte: str
    """Return only rows where `open_at` is on or before the given value.

    A bare `YYYY-MM-DD` date expands to the end of that day (UTC), so this matches
    through the end of that day. See
    [Range filters](https://docs.clearstreet.com/guides/api-fundamentals#range-filters)
    for accepted formats, bare-date expansion, and combining bounds. Returns 400 if
    the resulting range is inverted.
    """
