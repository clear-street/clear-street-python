# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

__all__ = ["NewOrderOcoRequestParam"]


class NewOrderOcoRequestParam(TypedDict, total=False):
    """One-cancels-other (OCO) order: filling any order cancels the others."""

    oco: Required[Iterable["OrderSubmissionRequestParam"]]
    """The linked orders."""


from .order_submission_request_param import OrderSubmissionRequestParam
