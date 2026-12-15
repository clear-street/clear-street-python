# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from typing_extensions import Literal, Annotated, TypedDict

from ..._types import SequenceNotStr, Base64FileInput
from ..._utils import PropertyInfo

__all__ = ["InstrumentGetPredictionMarketsParams"]


class InstrumentGetPredictionMarketsParams(TypedDict, total=False):
    event_code: str
    """Event code; returns the markets of the event.

    Mutually exclusive with `market_ids`. With neither, returns every listable
    market.
    """

    market_ids: SequenceNotStr[str]
    """Comma-separated market ids (UUID) or tickers, 1-100, in any status.

    Mutually exclusive with `event_code`, and not combinable with `sort_by`,
    `sort_direction` or `min_volume_24h`. An empty value returns `400`.
    """

    min_volume_24h: str
    """Keeps markets traded at least this many contracts in the last 24 hours.

    Markets with no stored volume are dropped. Must not be negative.
    """

    page_size: int
    """The number of items to return per page.

    Only used when page_token is not provided. A value of 0 is rejected; a value
    above the maximum is treated as the maximum.
    """

    page_token: Annotated[Union[str, Base64FileInput], PropertyInfo(format="base64")]
    """Token for retrieving the next or previous page of results.

    Contains encoded pagination state; when provided, page_size is ignored.
    """

    sort_by: Literal["VOLUME", "VOLUME_24H", "PRICE_MOVE_24H"]
    """Sort key.

    Defaults to the market ticker. Markets with no value for the key come last in
    both directions. Ties break on market ticker ascending. Not combinable with
    `market_ids`.
    """

    sort_direction: Literal["ASC", "DESC"]
    """Sort direction. Defaults to ascending."""

    statuses: List[Literal["OPEN", "UNOPENED", "PAUSED", "CLOSED", "SETTLED"]]
    """
    Comma-separated statuses to keep: `OPEN`, `UNOPENED`, `PAUSED`, `CLOSED`,
    `SETTLED`. Defaults to `OPEN` with `event_code` or no selector, and to every
    status with `market_ids`. Without a selector only `OPEN` and `UNOPENED` are
    accepted. Unrecognized values are ignored. An empty value is the same as
    omitting it.
    """
