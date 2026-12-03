# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Union
from typing_extensions import TypeAlias, TypeAliasType

from ..._compat import PYDANTIC_V1

__all__ = ["ContingentOrderResponse"]

if TYPE_CHECKING or not PYDANTIC_V1:
    ContingentOrderResponse = TypeAliasType("ContingentOrderResponse", Union["Order", "OcoResponse", "OtoResponse"])
else:
    ContingentOrderResponse: TypeAlias = Union["Order", "OcoResponse", "OtoResponse"]

from .order import Order
from .oco_response import OcoResponse
from .oto_response import OtoResponse
