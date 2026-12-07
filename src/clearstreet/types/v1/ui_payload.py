# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .ui_node import UiNode
from ..._models import BaseModel
from .ui_status import UiStatus

__all__ = ["UiPayload"]


class UiPayload(BaseModel):
    """Model-composed UI, built only from Omni's built-in component catalog.

    Omni composes a UI in the background after the response is saved, so a UI can
    be `pending` when you first read the message. Read the message again until no
    `ui` part is `pending`.
    """

    status: UiStatus
    """Whether the UI is still composing, composed, or could not be composed."""

    ui_id: str
    """Stable identifier of this UI within the message."""

    root: Optional[UiNode] = None
    """Root of the component tree. Present only when `status` is `ready`."""
