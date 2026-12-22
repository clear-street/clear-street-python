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

    instrument_id: Required[SecurityIdentifier]
    """Trading symbol (e.g. "AAPL" or OSI symbol for options)"""

    position_intent: Required[RequestPositionEffect]
    """Open or close intent for this leg. Use `OPEN` or `CLOSE`."""

    ratio: Required[str]
    """Positive whole number of contracts this leg trades per strategy unit.

    The ratios across all legs must be in lowest terms: send 1 and 1, not 2 and 2.
    """

    side: Required[Side]
    """Leg side (BUY or SELL)."""

    id: Optional[str]
    """Optional client reference for the leg. The order response does not return it."""
