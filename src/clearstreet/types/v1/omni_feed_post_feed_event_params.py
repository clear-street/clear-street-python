# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .feed_event_param import FeedEventParam

__all__ = ["OmniFeedPostFeedEventParams"]


class OmniFeedPostFeedEventParams(TypedDict, total=False):
    event: Required[FeedEventParam]
    """The event to record."""
