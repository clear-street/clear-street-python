# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .side import Side
from ..._models import BaseModel
from .event_contract_side import EventContractSide

__all__ = ["EventContractOrder"]


class EventContractOrder(BaseModel):
    """
    Effective action from the recorded order classification, with prices for the displayed outcome.
    NO prices are the cached payout minus the corresponding YES price. The payout defaults to $1
    when unavailable from the instrument cache.
    Existing top-level side and prices retain their YES-based meaning.
    """

    action: Side
    """
    BUY or SELL of `outcome_side` based on the order's recorded classification. The
    label can change if the engine reclassifies a queued order at release.
    """

    outcome_side: EventContractSide
    """Contract the effective action buys or sells."""

    average_fill_price: Optional[str] = None
    """Average fill price for `outcome_side`.

    Omitted before the first fill. When a null/undefined value is observed, it
    indicates that there is no available data.
    """

    limit_price: Optional[str] = None
    """Limit price for `outcome_side`.

    Omitted if there is no limit price. When a null/undefined value is observed, it
    indicates that there is no available data.
    """
