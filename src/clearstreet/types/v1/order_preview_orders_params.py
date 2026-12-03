# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

__all__ = ["OrderPreviewOrdersParams"]


class OrderPreviewOrdersParams(TypedDict, total=False):
    preview: Required[Iterable["OrderSubmissionRequestParam"]]


from .order_submission_request_param import OrderSubmissionRequestParam
