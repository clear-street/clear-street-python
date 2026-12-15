# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal, TypeAlias

__all__ = ["PredictionSeriesFrequency"]

PredictionSeriesFrequency: TypeAlias = Literal[
    "FIFTEEN_MIN", "HOURLY", "DAILY", "WEEKLY", "MONTHLY", "QUARTERLY", "ANNUAL", "ONE_OFF", "CUSTOM"
]
