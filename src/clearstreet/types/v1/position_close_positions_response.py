# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ..shared.base_response import BaseResponse

__all__ = ["PositionClosePositionsResponse"]


class PositionClosePositionsResponse(BaseResponse):
    data: "OrderList"


from .order_list import OrderList
