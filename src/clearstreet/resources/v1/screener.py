# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import typing_extensions
from typing import Iterable, Optional

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ...types.v1 import (
    Pagination,
    screener_patch_screener_params,
    screener_create_screener_params,
    screener_search_screener_params,
    screener_replace_screener_params,
)
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.v1.pagination import Pagination
from ...types.v1.field_ref_param import FieldRefParam
from ...types.v1.sort_spec_param import SortSpecParam
from ...types.v1.search_filter_param import SearchFilterParam
from ...types.v1.screener_get_screeners_response import ScreenerGetScreenersResponse
from ...types.v1.screener_patch_screener_response import ScreenerPatchScreenerResponse
from ...types.v1.screener_create_screener_response import ScreenerCreateScreenerResponse
from ...types.v1.screener_search_screener_response import ScreenerSearchScreenerResponse
from ...types.v1.screener_replace_screener_response import ScreenerReplaceScreenerResponse
from ...types.v1.screener_get_screener_by_id_response import ScreenerGetScreenerByIDResponse
from ...types.v1.screener_get_screener_catalog_response import ScreenerGetScreenerCatalogResponse

__all__ = ["ScreenerResource", "AsyncScreenerResource"]


class ScreenerResource(SyncAPIResource):
    """Search instruments and manage saved screeners."""

    @cached_property
    def with_raw_response(self) -> ScreenerResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/clear-street/clear-street-python#accessing-raw-response-data-eg-headers
        """
        return ScreenerResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ScreenerResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/clear-street/clear-street-python#with_streaming_response
        """
        return ScreenerResourceWithStreamingResponse(self)

    def create_screener(
        self,
        *,
        columns: Optional[Iterable[FieldRefParam]] | Omit = omit,
        filters: Optional[Iterable[SearchFilterParam]] | Omit = omit,
        name: Optional[str] | Omit = omit,
        shared: Optional[bool] | Omit = omit,
        sorts: Optional[Iterable[SortSpecParam]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ScreenerCreateScreenerResponse:
        """
        Create a saved screener configuration.

        Persists a screener configuration for the authenticated user.

        Args:
          columns: Structured field references to include when running this screener

          filters: Structured search filter criteria

          name: The name for this screener configuration

          shared: Whether any user may fetch this screener by id. Omit to leave the existing value
              unchanged (defaults to `false` when creating).

          sorts: Multi-field sort specifications

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/saved-screeners",
            body=maybe_transform(
                {
                    "columns": columns,
                    "filters": filters,
                    "name": name,
                    "shared": shared,
                    "sorts": sorts,
                },
                screener_create_screener_params.ScreenerCreateScreenerParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ScreenerCreateScreenerResponse,
        )

    def delete_screener(
        self,
        screener_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete a saved screener configuration.

        Deletes the screener configuration for the authenticated user.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not screener_id:
            raise ValueError(f"Expected a non-empty value for `screener_id` but received {screener_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/v1/saved-screeners/{screener_id}", screener_id=screener_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def get_screener_by_id(
        self,
        screener_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ScreenerGetScreenerByIDResponse:
        """
        Get a saved screener configuration by ID.

        Returns a single screener configuration for the authenticated user.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not screener_id:
            raise ValueError(f"Expected a non-empty value for `screener_id` but received {screener_id!r}")
        return self._get(
            path_template("/v1/saved-screeners/{screener_id}", screener_id=screener_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ScreenerGetScreenerByIDResponse,
        )

    def get_screener_catalog(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ScreenerGetScreenerCatalogResponse:
        """
        Returns the complete screener field catalog: the field `kinds`, the per-field
        data, the enum universes, the request-side `rules`, the built-in variables and
        modifiers, and the `POST /screener` default response fields.

        `POST /screener` field references are validated against this catalog; its
        `rules` object documents how to compose a valid request.
        """
        return self._get(
            "/v1/screener/catalog",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ScreenerGetScreenerCatalogResponse,
        )

    def get_screeners(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ScreenerGetScreenersResponse:
        """
        List saved screener configurations.

        Returns all screener configurations for the authenticated user.
        """
        return self._get(
            "/v1/saved-screeners",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ScreenerGetScreenersResponse,
        )

    def patch_screener(
        self,
        screener_id: str,
        *,
        columns: Optional[Iterable[FieldRefParam]] | Omit = omit,
        filters: Optional[Iterable[SearchFilterParam]] | Omit = omit,
        name: Optional[str] | Omit = omit,
        shared: Optional[bool] | Omit = omit,
        sorts: Optional[Iterable[SortSpecParam]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ScreenerPatchScreenerResponse:
        """Partially update a saved screener configuration.

        Every field is optional.

        Omitting a field, or sending it as `null`, leaves the
        stored value unchanged. Sending a field's empty value clears it: `columns: []`
        clears the stored columns, `sorts: []` clears the stored sort, and `filters: []`
        clears the stored filters. `name: ""` is rejected -- a screener's name cannot be
        cleared. `shared: false` sets it to `false`; it is a value, not a clear.

        Unknown fields are rejected with a 422.

        Args:
          columns: Structured field references to include when running this screener. Omit or send
              `null` to leave unchanged; `[]` clears the stored columns.

          filters: Structured search filter criteria. Omit or send `null` to leave unchanged; `[]`
              clears the stored filters.

          name: The name for this screener configuration. Omit or send `null` to leave
              unchanged. Cannot be set to an empty string.

          shared: Whether any user may fetch this screener by id. Omit or send `null` to leave
              unchanged. `false` is a value, not a clear.

          sorts: Multi-field sort specifications. Omit or send `null` to leave unchanged; `[]`
              clears the stored sort.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not screener_id:
            raise ValueError(f"Expected a non-empty value for `screener_id` but received {screener_id!r}")
        return self._patch(
            path_template("/v1/saved-screeners/{screener_id}", screener_id=screener_id),
            body=maybe_transform(
                {
                    "columns": columns,
                    "filters": filters,
                    "name": name,
                    "shared": shared,
                    "sorts": sorts,
                },
                screener_patch_screener_params.ScreenerPatchScreenerParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ScreenerPatchScreenerResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def replace_screener(
        self,
        screener_id: str,
        *,
        columns: Optional[Iterable[FieldRefParam]] | Omit = omit,
        filters: Optional[Iterable[SearchFilterParam]] | Omit = omit,
        name: Optional[str] | Omit = omit,
        shared: Optional[bool] | Omit = omit,
        sorts: Optional[Iterable[SortSpecParam]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ScreenerReplaceScreenerResponse:
        """
        Update a saved screener configuration.

        Replaces the screener configuration for the authenticated user. If `name` is
        null, the existing name is preserved.

        Deprecated -- use `PATCH /saved-screeners/{screener_id}`; PUT replaces omitted
        `columns`, `filters` and `sorts` with empty values.

        Args:
          columns: Structured field references to include when running this screener

          filters: Structured search filter criteria

          name: The name for this screener configuration

          shared: Whether any user may fetch this screener by id. Omit to leave the existing value
              unchanged (defaults to `false` when creating).

          sorts: Multi-field sort specifications

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not screener_id:
            raise ValueError(f"Expected a non-empty value for `screener_id` but received {screener_id!r}")
        return self._put(
            path_template("/v1/saved-screeners/{screener_id}", screener_id=screener_id),
            body=maybe_transform(
                {
                    "columns": columns,
                    "filters": filters,
                    "name": name,
                    "shared": shared,
                    "sorts": sorts,
                },
                screener_replace_screener_params.ScreenerReplaceScreenerParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ScreenerReplaceScreenerResponse,
        )

    def search_screener(
        self,
        *,
        columns: Optional[Iterable[FieldRefParam]] | Omit = omit,
        filters: Optional[Iterable[SearchFilterParam]] | Omit = omit,
        page_size: Optional[int] | Omit = omit,
        page_token: Optional[Pagination] | Omit = omit,
        sort_case_sensitive: Optional[bool] | Omit = omit,
        sorts: Optional[Iterable[SortSpecParam]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ScreenerSearchScreenerResponse:
        """
        Search instruments using structured filters.

        Compose a request with `filters`, plus optional `sorts`, `columns`, and
        `page_size`/`page_token` for pagination. Each filter pairs a field reference
        (`left`) with an operator (`op`, e.g. `GREATER_OR_EQUAL`, `BETWEEN`) and
        comparison values (`right`), which can be literals or date variables such as
        `today` with a modifier. Field names, periods, and lookbacks come from the
        screener field catalog. `sorts` order results; `columns` selects which fields
        appear in each row (the default field set when omitted).

        The response is a paginated, columnar list of matching instruments. Each row is
        an array of column objects, each with a display `name`, the `field` reference,
        an optional value `type` hint (e.g. `CURR_USD`, `PERCENT`), and the `value`. An
        `instrument_id` column is always prepended. Metadata carries `total_items`,
        `total_pages`, and `next_page_token` for paging.

        Screener results can shuffle between calls; reconcile by re-checking rows across
        pages rather than assuming stable ordering.

        Args:
          columns: Subset of fields to include in the response.

          filters: Filter conditions to apply.

          page_size: The number of items to return per page (only used when page_token is not
              provided)

          page_token: Token for retrieving the next page of results. Contains encoded pagination state
              (limit + offset). When provided, page_size is ignored.

          sort_case_sensitive: Whether string sorts should be case-sensitive (default: false).

          sorts: Multi-field sort specifications.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/screener",
            body=maybe_transform(
                {
                    "columns": columns,
                    "filters": filters,
                    "page_size": page_size,
                    "page_token": page_token,
                    "sort_case_sensitive": sort_case_sensitive,
                    "sorts": sorts,
                },
                screener_search_screener_params.ScreenerSearchScreenerParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ScreenerSearchScreenerResponse,
        )


class AsyncScreenerResource(AsyncAPIResource):
    """Search instruments and manage saved screeners."""

    @cached_property
    def with_raw_response(self) -> AsyncScreenerResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/clear-street/clear-street-python#accessing-raw-response-data-eg-headers
        """
        return AsyncScreenerResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncScreenerResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/clear-street/clear-street-python#with_streaming_response
        """
        return AsyncScreenerResourceWithStreamingResponse(self)

    async def create_screener(
        self,
        *,
        columns: Optional[Iterable[FieldRefParam]] | Omit = omit,
        filters: Optional[Iterable[SearchFilterParam]] | Omit = omit,
        name: Optional[str] | Omit = omit,
        shared: Optional[bool] | Omit = omit,
        sorts: Optional[Iterable[SortSpecParam]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ScreenerCreateScreenerResponse:
        """
        Create a saved screener configuration.

        Persists a screener configuration for the authenticated user.

        Args:
          columns: Structured field references to include when running this screener

          filters: Structured search filter criteria

          name: The name for this screener configuration

          shared: Whether any user may fetch this screener by id. Omit to leave the existing value
              unchanged (defaults to `false` when creating).

          sorts: Multi-field sort specifications

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/saved-screeners",
            body=await async_maybe_transform(
                {
                    "columns": columns,
                    "filters": filters,
                    "name": name,
                    "shared": shared,
                    "sorts": sorts,
                },
                screener_create_screener_params.ScreenerCreateScreenerParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ScreenerCreateScreenerResponse,
        )

    async def delete_screener(
        self,
        screener_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete a saved screener configuration.

        Deletes the screener configuration for the authenticated user.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not screener_id:
            raise ValueError(f"Expected a non-empty value for `screener_id` but received {screener_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/v1/saved-screeners/{screener_id}", screener_id=screener_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def get_screener_by_id(
        self,
        screener_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ScreenerGetScreenerByIDResponse:
        """
        Get a saved screener configuration by ID.

        Returns a single screener configuration for the authenticated user.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not screener_id:
            raise ValueError(f"Expected a non-empty value for `screener_id` but received {screener_id!r}")
        return await self._get(
            path_template("/v1/saved-screeners/{screener_id}", screener_id=screener_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ScreenerGetScreenerByIDResponse,
        )

    async def get_screener_catalog(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ScreenerGetScreenerCatalogResponse:
        """
        Returns the complete screener field catalog: the field `kinds`, the per-field
        data, the enum universes, the request-side `rules`, the built-in variables and
        modifiers, and the `POST /screener` default response fields.

        `POST /screener` field references are validated against this catalog; its
        `rules` object documents how to compose a valid request.
        """
        return await self._get(
            "/v1/screener/catalog",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ScreenerGetScreenerCatalogResponse,
        )

    async def get_screeners(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ScreenerGetScreenersResponse:
        """
        List saved screener configurations.

        Returns all screener configurations for the authenticated user.
        """
        return await self._get(
            "/v1/saved-screeners",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ScreenerGetScreenersResponse,
        )

    async def patch_screener(
        self,
        screener_id: str,
        *,
        columns: Optional[Iterable[FieldRefParam]] | Omit = omit,
        filters: Optional[Iterable[SearchFilterParam]] | Omit = omit,
        name: Optional[str] | Omit = omit,
        shared: Optional[bool] | Omit = omit,
        sorts: Optional[Iterable[SortSpecParam]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ScreenerPatchScreenerResponse:
        """Partially update a saved screener configuration.

        Every field is optional.

        Omitting a field, or sending it as `null`, leaves the
        stored value unchanged. Sending a field's empty value clears it: `columns: []`
        clears the stored columns, `sorts: []` clears the stored sort, and `filters: []`
        clears the stored filters. `name: ""` is rejected -- a screener's name cannot be
        cleared. `shared: false` sets it to `false`; it is a value, not a clear.

        Unknown fields are rejected with a 422.

        Args:
          columns: Structured field references to include when running this screener. Omit or send
              `null` to leave unchanged; `[]` clears the stored columns.

          filters: Structured search filter criteria. Omit or send `null` to leave unchanged; `[]`
              clears the stored filters.

          name: The name for this screener configuration. Omit or send `null` to leave
              unchanged. Cannot be set to an empty string.

          shared: Whether any user may fetch this screener by id. Omit or send `null` to leave
              unchanged. `false` is a value, not a clear.

          sorts: Multi-field sort specifications. Omit or send `null` to leave unchanged; `[]`
              clears the stored sort.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not screener_id:
            raise ValueError(f"Expected a non-empty value for `screener_id` but received {screener_id!r}")
        return await self._patch(
            path_template("/v1/saved-screeners/{screener_id}", screener_id=screener_id),
            body=await async_maybe_transform(
                {
                    "columns": columns,
                    "filters": filters,
                    "name": name,
                    "shared": shared,
                    "sorts": sorts,
                },
                screener_patch_screener_params.ScreenerPatchScreenerParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ScreenerPatchScreenerResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def replace_screener(
        self,
        screener_id: str,
        *,
        columns: Optional[Iterable[FieldRefParam]] | Omit = omit,
        filters: Optional[Iterable[SearchFilterParam]] | Omit = omit,
        name: Optional[str] | Omit = omit,
        shared: Optional[bool] | Omit = omit,
        sorts: Optional[Iterable[SortSpecParam]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ScreenerReplaceScreenerResponse:
        """
        Update a saved screener configuration.

        Replaces the screener configuration for the authenticated user. If `name` is
        null, the existing name is preserved.

        Deprecated -- use `PATCH /saved-screeners/{screener_id}`; PUT replaces omitted
        `columns`, `filters` and `sorts` with empty values.

        Args:
          columns: Structured field references to include when running this screener

          filters: Structured search filter criteria

          name: The name for this screener configuration

          shared: Whether any user may fetch this screener by id. Omit to leave the existing value
              unchanged (defaults to `false` when creating).

          sorts: Multi-field sort specifications

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not screener_id:
            raise ValueError(f"Expected a non-empty value for `screener_id` but received {screener_id!r}")
        return await self._put(
            path_template("/v1/saved-screeners/{screener_id}", screener_id=screener_id),
            body=await async_maybe_transform(
                {
                    "columns": columns,
                    "filters": filters,
                    "name": name,
                    "shared": shared,
                    "sorts": sorts,
                },
                screener_replace_screener_params.ScreenerReplaceScreenerParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ScreenerReplaceScreenerResponse,
        )

    async def search_screener(
        self,
        *,
        columns: Optional[Iterable[FieldRefParam]] | Omit = omit,
        filters: Optional[Iterable[SearchFilterParam]] | Omit = omit,
        page_size: Optional[int] | Omit = omit,
        page_token: Optional[Pagination] | Omit = omit,
        sort_case_sensitive: Optional[bool] | Omit = omit,
        sorts: Optional[Iterable[SortSpecParam]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ScreenerSearchScreenerResponse:
        """
        Search instruments using structured filters.

        Compose a request with `filters`, plus optional `sorts`, `columns`, and
        `page_size`/`page_token` for pagination. Each filter pairs a field reference
        (`left`) with an operator (`op`, e.g. `GREATER_OR_EQUAL`, `BETWEEN`) and
        comparison values (`right`), which can be literals or date variables such as
        `today` with a modifier. Field names, periods, and lookbacks come from the
        screener field catalog. `sorts` order results; `columns` selects which fields
        appear in each row (the default field set when omitted).

        The response is a paginated, columnar list of matching instruments. Each row is
        an array of column objects, each with a display `name`, the `field` reference,
        an optional value `type` hint (e.g. `CURR_USD`, `PERCENT`), and the `value`. An
        `instrument_id` column is always prepended. Metadata carries `total_items`,
        `total_pages`, and `next_page_token` for paging.

        Screener results can shuffle between calls; reconcile by re-checking rows across
        pages rather than assuming stable ordering.

        Args:
          columns: Subset of fields to include in the response.

          filters: Filter conditions to apply.

          page_size: The number of items to return per page (only used when page_token is not
              provided)

          page_token: Token for retrieving the next page of results. Contains encoded pagination state
              (limit + offset). When provided, page_size is ignored.

          sort_case_sensitive: Whether string sorts should be case-sensitive (default: false).

          sorts: Multi-field sort specifications.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/screener",
            body=await async_maybe_transform(
                {
                    "columns": columns,
                    "filters": filters,
                    "page_size": page_size,
                    "page_token": page_token,
                    "sort_case_sensitive": sort_case_sensitive,
                    "sorts": sorts,
                },
                screener_search_screener_params.ScreenerSearchScreenerParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ScreenerSearchScreenerResponse,
        )


class ScreenerResourceWithRawResponse:
    def __init__(self, screener: ScreenerResource) -> None:
        self._screener = screener

        self.create_screener = to_raw_response_wrapper(
            screener.create_screener,
        )
        self.delete_screener = to_raw_response_wrapper(
            screener.delete_screener,
        )
        self.get_screener_by_id = to_raw_response_wrapper(
            screener.get_screener_by_id,
        )
        self.get_screener_catalog = to_raw_response_wrapper(
            screener.get_screener_catalog,
        )
        self.get_screeners = to_raw_response_wrapper(
            screener.get_screeners,
        )
        self.patch_screener = to_raw_response_wrapper(
            screener.patch_screener,
        )
        self.replace_screener = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                screener.replace_screener,  # pyright: ignore[reportDeprecated],
            )
        )
        self.search_screener = to_raw_response_wrapper(
            screener.search_screener,
        )


class AsyncScreenerResourceWithRawResponse:
    def __init__(self, screener: AsyncScreenerResource) -> None:
        self._screener = screener

        self.create_screener = async_to_raw_response_wrapper(
            screener.create_screener,
        )
        self.delete_screener = async_to_raw_response_wrapper(
            screener.delete_screener,
        )
        self.get_screener_by_id = async_to_raw_response_wrapper(
            screener.get_screener_by_id,
        )
        self.get_screener_catalog = async_to_raw_response_wrapper(
            screener.get_screener_catalog,
        )
        self.get_screeners = async_to_raw_response_wrapper(
            screener.get_screeners,
        )
        self.patch_screener = async_to_raw_response_wrapper(
            screener.patch_screener,
        )
        self.replace_screener = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                screener.replace_screener,  # pyright: ignore[reportDeprecated],
            )
        )
        self.search_screener = async_to_raw_response_wrapper(
            screener.search_screener,
        )


class ScreenerResourceWithStreamingResponse:
    def __init__(self, screener: ScreenerResource) -> None:
        self._screener = screener

        self.create_screener = to_streamed_response_wrapper(
            screener.create_screener,
        )
        self.delete_screener = to_streamed_response_wrapper(
            screener.delete_screener,
        )
        self.get_screener_by_id = to_streamed_response_wrapper(
            screener.get_screener_by_id,
        )
        self.get_screener_catalog = to_streamed_response_wrapper(
            screener.get_screener_catalog,
        )
        self.get_screeners = to_streamed_response_wrapper(
            screener.get_screeners,
        )
        self.patch_screener = to_streamed_response_wrapper(
            screener.patch_screener,
        )
        self.replace_screener = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                screener.replace_screener,  # pyright: ignore[reportDeprecated],
            )
        )
        self.search_screener = to_streamed_response_wrapper(
            screener.search_screener,
        )


class AsyncScreenerResourceWithStreamingResponse:
    def __init__(self, screener: AsyncScreenerResource) -> None:
        self._screener = screener

        self.create_screener = async_to_streamed_response_wrapper(
            screener.create_screener,
        )
        self.delete_screener = async_to_streamed_response_wrapper(
            screener.delete_screener,
        )
        self.get_screener_by_id = async_to_streamed_response_wrapper(
            screener.get_screener_by_id,
        )
        self.get_screener_catalog = async_to_streamed_response_wrapper(
            screener.get_screener_catalog,
        )
        self.get_screeners = async_to_streamed_response_wrapper(
            screener.get_screeners,
        )
        self.patch_screener = async_to_streamed_response_wrapper(
            screener.patch_screener,
        )
        self.replace_screener = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                screener.replace_screener,  # pyright: ignore[reportDeprecated],
            )
        )
        self.search_screener = async_to_streamed_response_wrapper(
            screener.search_screener,
        )
