# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Union
from typing_extensions import TypeAlias, TypeAliasType

from ..._compat import PYDANTIC_V1
from .new_order_request_param import NewOrderRequestParam
from .new_order_multileg_request_param import NewOrderMultilegRequestParam

__all__ = ["OrderSubmissionRequestParam"]

if TYPE_CHECKING or not PYDANTIC_V1:
    OrderSubmissionRequestParam = TypeAliasType(
        "OrderSubmissionRequestParam",
        Union[NewOrderMultilegRequestParam, NewOrderRequestParam, "NewOrderOtoRequestParam", "NewOrderOcoRequestParam"],
    )
else:
    OrderSubmissionRequestParam: TypeAlias = Union[
        NewOrderMultilegRequestParam, NewOrderRequestParam, "NewOrderOtoRequestParam", "NewOrderOcoRequestParam"
    ]

from .new_order_oco_request_param import NewOrderOcoRequestParam
from .new_order_oto_request_param import NewOrderOtoRequestParam
