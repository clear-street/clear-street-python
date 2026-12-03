# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .side import Side
from ..._models import BaseModel
from .event_contract_side import EventContractSide

__all__ = ["EventContractExecution"]


class EventContractExecution(BaseModel):
    """
    Effective action inherited from the parent order, with a fill price for the displayed outcome.
    The NO fill price is the cached payout minus the YES fill price. The payout defaults to $1
    when unavailable from the instrument cache.
    This is the order's classification, not a per-fill open/close accounting attribution.
    """

    action: Side
    """BUY or SELL of `outcome_side`, inherited from the parent classification."""

    outcome_side: EventContractSide
    """Contract the parent order's effective action buys or sells."""

    price: Optional[str] = None
    """
    Fill price for `outcome_side`. When a null/undefined value is observed, it
    indicates that there is no available data.
    """
