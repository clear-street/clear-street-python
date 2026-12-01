# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

from .side import Side
from .security_identifier import SecurityIdentifier
from .request_position_effect import RequestPositionEffect

__all__ = ["NewOrderMultilegLegRequestParam"]


class NewOrderMultilegLegRequestParam(TypedDict, total=False):
    """A single leg in a multileg strategy request."""

    ratio: Required[str]
    """Ratio for the leg."""

    side: Required[Side]
    """Leg side (BUY or SELL)."""

    id: Optional[str]
    """Optional leg reference identifier."""

    instrument_id: Optional[SecurityIdentifier]
    """Trading symbol (e.g. "AAPL" or OSI symbol for options)"""

    position_intent: Optional[RequestPositionEffect]
    """Required. Open/close intent for this leg."""
