# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from ..._models import BaseModel

__all__ = ["LocateRate"]


class LocateRate(BaseModel):
    """A locate borrow rate for an instrument."""

    instrument_id: str
    """Instrument id the rate applies to."""

    rate: str
    """Annualized borrow rate as a signed decimal (e.g.

    0.037012 for 3.7012%). A positive rate is a credit to the account that holds the
    short position; a negative rate is a charge.
    """

    as_of: Optional[datetime] = None
    """When the rate was requested from the locates venue."""
