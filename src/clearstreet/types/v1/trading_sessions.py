# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel
from .session_schedule import SessionSchedule

__all__ = ["TradingSessions"]


class TradingSessions(BaseModel):
    """Trading sessions for a market day with full timestamps"""

    after_hours: Optional[SessionSchedule] = None
    """
    After-hours session schedule, null if not available When a null/undefined value
    is observed, it indicates it does not apply.
    """

    maintenance: Optional[SessionSchedule] = None
    """Scheduled maintenance window.

    The market is closed inside it, even when it falls within another session. Null
    if none is scheduled for the day. When a null/undefined value is observed, it
    indicates it does not apply.
    """

    overnight: Optional[SessionSchedule] = None
    """
    Overnight session schedule (prior evening through early morning), null if not
    available When a null/undefined value is observed, it indicates it does not
    apply.
    """

    pre_market: Optional[SessionSchedule] = None
    """
    Pre-market session schedule, null if not available When a null/undefined value
    is observed, it indicates it does not apply.
    """

    regular: Optional[SessionSchedule] = None
    """
    Regular trading session schedule, null if holiday/weekend When a null/undefined
    value is observed, it indicates it does not apply.
    """

    weekend: Optional[SessionSchedule] = None
    """
    Weekend session schedule, present only for the first trading day after a
    weekend; null otherwise When a null/undefined value is observed, it indicates it
    does not apply.
    """
