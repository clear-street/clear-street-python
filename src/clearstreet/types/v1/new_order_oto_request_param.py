# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["NewOrderOtoRequestParam"]


class NewOrderOtoRequestParam(TypedDict, total=False):
    """
    One-triggers-other (OTO) order: the triggered order is submitted once the
    triggering order fills.
    """

    triggered: Required["OrderSubmissionRequestParam"]
    """The order submitted when the triggering order fills."""

    triggering: Required["OrderSubmissionRequestParam"]
    """The order that, once filled, triggers the second order."""


from .order_submission_request_param import OrderSubmissionRequestParam
