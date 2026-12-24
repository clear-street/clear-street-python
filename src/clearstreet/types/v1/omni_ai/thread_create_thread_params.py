# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Required, TypedDict

from ..capability import Capability
from .conversation_mode import ConversationMode
from .turn_context_param import TurnContextParam
from .deep_insights_target_param import DeepInsightsTargetParam

__all__ = ["ThreadCreateThreadParams"]


class ThreadCreateThreadParams(TypedDict, total=False):
    type: Required[ConversationMode]
    """Thread creation mode."""

    account_id: Optional[int]
    """Selected account for creation or the first account-linked turn.

    Omit for an unlinked conversation. An existing account link remains
    authoritative even when another account is selected.
    """

    capabilities: List[Capability]

    context: Optional[TurnContextParam]
    """Snapshots for the first instant-chat message. Omit to attach no new context."""

    target: Optional[DeepInsightsTargetParam]
    """Deep-insights target payload."""

    text: Optional[str]
    """Instant-chat message.

    Tabs and line breaks are the only allowed control characters.
    """

    thesis: Optional[str]
    """Research thesis. Tabs and line breaks are the only allowed control characters."""
