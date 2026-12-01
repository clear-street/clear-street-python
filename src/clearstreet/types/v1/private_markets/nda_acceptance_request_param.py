# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["NdaAcceptanceRequestParam"]


class NdaAcceptanceRequestParam(TypedDict, total=False):
    """Explicit electronic acceptance of the NDA rendered by the client."""

    accepted: Required[bool]
    """Must be true; confirms affirmative assent."""

    agreement_id: Required[str]
    """Exact agreement id returned by offering detail."""

    authority_confirmed: Required[bool]
    """Must be true; confirms the signer may bind the account-holder entity."""
