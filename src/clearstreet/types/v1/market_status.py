# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .day_type import DayType
from ..._models import BaseModel
from .session_schedule import SessionSchedule
from .market_session_type import MarketSessionType

__all__ = ["MarketStatus"]


class MarketStatus(BaseModel):
    """Market status information"""

    day_type: DayType
    """The type of trading day"""

    is_open: bool
    """Whether the market is currently open (real-time)"""

    current_session: Optional[MarketSessionType] = None
    """
    Current session type if market is open, null if closed When a null/undefined
    value is observed, it indicates it does not apply.
    """

    current_session_window: Optional[SessionSchedule] = None
    """
    Schedule of `current_session`, wherever it falls in `today_sessions` or
    `next_sessions`. Null if the market is closed or `date` is not today. When a
    null/undefined value is observed, it indicates it does not apply.
    """

    next_session: Optional[MarketSessionType] = None
    """The next session to open.

    Null if `date` is not today. When a null/undefined value is observed, it
    indicates it does not apply.
    """

    next_session_window: Optional[SessionSchedule] = None
    """Schedule of `next_session`.

    It can fall after `next_sessions` when the next trading day's session is already
    open. Null if `date` is not today. When a null/undefined value is observed, it
    indicates it does not apply.
    """
