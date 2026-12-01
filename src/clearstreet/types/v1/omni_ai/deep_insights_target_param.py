# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .deep_insights_target_type import DeepInsightsTargetType

__all__ = ["DeepInsightsTargetParam"]


class DeepInsightsTargetParam(TypedDict, total=False):
    """Deep-insights target payload."""

    ticker: Required[str]

    type: Required[DeepInsightsTargetType]
    """Deep-insights target type. Launch supports ticker-only."""
