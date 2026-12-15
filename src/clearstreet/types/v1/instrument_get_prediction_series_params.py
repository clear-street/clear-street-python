# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Annotated, TypedDict

from ..._types import SequenceNotStr, Base64FileInput
from ..._utils import PropertyInfo

__all__ = ["InstrumentGetPredictionSeriesParams"]


class InstrumentGetPredictionSeriesParams(TypedDict, total=False):
    categories: SequenceNotStr[str]
    """Comma-separated categories.

    Keeps series with a market in any of them, ignoring case. An empty value is the
    same as omitting it.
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
