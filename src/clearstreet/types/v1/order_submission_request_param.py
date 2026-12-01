# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import TypeAlias

from .new_order_request_param import NewOrderRequestParam
from .new_order_multileg_request_param import NewOrderMultilegRequestParam

__all__ = ["OrderSubmissionRequestParam"]

OrderSubmissionRequestParam: TypeAlias = Union[NewOrderMultilegRequestParam, NewOrderRequestParam]
