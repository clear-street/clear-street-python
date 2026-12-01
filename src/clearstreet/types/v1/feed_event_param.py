# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .feed_event_type import FeedEventType

__all__ = ["FeedEventParam"]


class FeedEventParam(TypedDict, total=False):
    """One interaction with one feed item."""

    item_id: Required[str]
    """The feed item the event concerns."""

    type: Required[FeedEventType]
    """What happened."""
