# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, Annotated, TypedDict

from ..._types import SequenceNotStr, Base64FileInput
from ..._utils import PropertyInfo

__all__ = ["PositionGetPositionsParams"]


class PositionGetPositionsParams(TypedDict, total=False):
    event_codes: SequenceNotStr[str]
    """
    > **Alpha** — this parameter is experimental and may change or be removed at any
    > time.

    Comma-separated event codes. Returns only event contract positions in these
    events, or in the series in `series_codes`. Matched case-insensitively; unknown
    codes match nothing.
    """

    instrument_ids: SequenceNotStr[str]
    """Comma-separated instrument identifiers"""

    instrument_type: Literal["COMMON_STOCK", "INDEX", "OPTION", "CASH", "EVENT_CONTRACT"]
    """Instrument type filter (e.g., COMMON_STOCK, OPTION)"""

    page_size: int
    """The number of items to return per page.

    Only used when page_token is not provided. A value of 0 is rejected; a value
    above the maximum is treated as the maximum.
    """

    page_token: Annotated[Union[str, Base64FileInput], PropertyInfo(format="base64")]
    """Token for retrieving the next or previous page of results.

    Contains encoded pagination state; when provided, page_size is ignored.
    """

    series_codes: SequenceNotStr[str]
    """
    > **Alpha** — this parameter is experimental and may change or be removed at any
    > time.

    Comma-separated series codes. Returns only event contract positions in these
    series, or in the events in `event_codes`. Matched case-insensitively; unknown
    codes match nothing.
    """

    sort_by: Literal[
        "SYMBOL",
        "INSTRUMENT_TYPE",
        "QUANTITY",
        "MARKET_VALUE",
        "POSITION_TYPE",
        "UNREALIZED_PNL",
        "DAILY_UNREALIZED_PNL",
        "DAILY_REALIZED_PNL",
    ]
    """Field to sort by"""

    sort_direction: Literal["ASC", "DESC"]
    """Sort direction"""
