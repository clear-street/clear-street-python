# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel
from .prediction_series_frequency import PredictionSeriesFrequency

__all__ = ["PredictionSeries"]


class PredictionSeries(BaseModel):
    """A prediction market series: a family of related markets that share a code."""

    code: str
    """Series code, shared by the markets in the family."""

    frequency: Optional[PredictionSeriesFrequency] = None
    """How often a prediction market series recurs."""

    image_url: Optional[str] = None
    """Image of the series. Absent when Kalshi has none."""
