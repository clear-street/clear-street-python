# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from . import v1
from .. import _compat
from .shared import APIError as APIError, BaseResponse as BaseResponse, ResponseMetadata as ResponseMetadata
from .security_type import SecurityType as SecurityType
from .sort_direction import SortDirection as SortDirection

# Rebuild cyclical models only after all modules are imported.
# This ensures that, when building the deferred (due to cyclical references) model schema,
# Pydantic can resolve the necessary references.
# See: https://github.com/pydantic/pydantic/issues/11250 for more context.
if _compat.PYDANTIC_V1:
    v1.oco_response.OcoResponse.update_forward_refs()  # type: ignore
    v1.order.Order.update_forward_refs()  # type: ignore
    v1.oto_response.OtoResponse.update_forward_refs()  # type: ignore
else:
    v1.oco_response.OcoResponse.model_rebuild(_parent_namespace_depth=0)
    v1.order.Order.model_rebuild(_parent_namespace_depth=0)
    v1.oto_response.OtoResponse.model_rebuild(_parent_namespace_depth=0)
