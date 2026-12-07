# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel
from .ui_payload import UiPayload

__all__ = ["ContentPartUiPayload"]


class ContentPartUiPayload(BaseModel):
    """Model-composed UI content part.

    Present only when the turn declared `RENDER_UI`.
    """

    payload: UiPayload
    """Model-composed UI, built only from Omni's built-in component catalog.

    Omni composes a UI in the background after the response is saved, so a UI can be
    `pending` when you first read the message. Read the message again until no `ui`
    part is `pending`.
    """
