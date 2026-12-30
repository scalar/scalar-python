# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

import httpx

from typing import List, Optional
from typing_extensions import Literal

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from .versions import (
    VersionsResource,
    AsyncVersionsResource,
    VersionsResourceWithRawResponse,
    AsyncVersionsResourceWithRawResponse,
    VersionsResourceWithStreamingResponse,
    AsyncVersionsResourceWithStreamingResponse,
)
from .repositories import (
    RepositoriesResource,
    AsyncRepositoriesResource,
    RepositoriesResourceWithRawResponse,
    AsyncRepositoriesResourceWithRawResponse,
    RepositoriesResourceWithStreamingResponse,
    AsyncRepositoriesResourceWithStreamingResponse,
)
from ...types.sdk_list_response import SdkListResponse
from ...types.shared.namespace import Namespace
from ...types.slug import Slug
from ...types import sdk_list_params, sdk_create_params, sdk_update_params, sdk_build_params
from ...types.shared.uid import UID
from ...types.shared.nanoid import Nanoid
from ...types.sdk import Sdk
from ...types.sdk_update_response import SdkUpdateResponse
from ...types.sdk_delete_response import SdkDeleteResponse
from ...types.sdk_build_response import SdkBuildResponse

__all__ = ["SdksResource", "AsyncSdksResource"]


class SdksResource(SyncAPIResource):
    @cached_property
    def versions(self) -> VersionsResource:
        return VersionsResource(self._client)

    @cached_property
    def repositories(self) -> RepositoriesResource:
        return RepositoriesResource(self._client)

    @cached_property
    def with_raw_response(self) -> SdksResourceWithRawResponse:
        return SdksResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SdksResourceWithStreamingResponse:
        return SdksResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        cursor: str | Omit = omit,
        namespace: Namespace | Omit = omit,
        slug: Slug | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> SdkListResponse:
        """
        List the SDKs on the team, a page of 50 at a time unless `limit` says otherwise: send the `nextCursor` of a page as `cursor` to get the next one. `namespace` and `slug` narrow the list to the SDKs that have them. `targets` are the languages its config declares, which the next build builds. `current` (the version label per language a request without a version serves) and each version label’s `languages`, highest label first, are what is served, and can include a language a later config dropped: a version keeps the languages its builds produced. Also returns the `currentVersion` and `latestVersion` tags.

        Args:
            cursor: The `nextCursor` of the previous page, to continue after it.
            namespace: Query parameter.
            slug: Query parameter.
            limit: Query parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            SdkListResponse: Default Response

        Example:
            ```python
            sdk = client.sdks.list()
            ```
        """
        return self._get(
            "/v1/sdks",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=maybe_transform(
                    {"cursor": cursor, "namespace": namespace, "slug": slug, "limit": limit},
                    sdk_list_params.SdkListParams,
                ),
            ),
            cast_to=SdkListResponse,
        )

    def create(
        self,
        *,
        api_uid: Nanoid,
        languages: List[
            Literal[
                "typescript",
                "python",
                "cli",
                "csharp",
                "java",
                "ruby",
                "php",
                "go",
                "rust",
                "kotlin",
                "swift",
                "cpp",
                "dart",
            ]
        ]
        | Omit = omit,
        title: str | Omit = omit,
        slug: Slug | Omit = omit,
        class_name: str | Omit = omit,
        config: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> UID:
        """
        Create an SDK from an existing API document on the team. Its current version must have content. Send languages or a config declaring targets; omit languages to derive them from config. SDK and target counts must fit the team plan. Config is a JSON string.

        Args:
            api_uid: Body parameter.
            languages: Languages to create. Defaults to the targets declared by config.
            title: Body parameter.
            slug: Body parameter.
            class_name: Body parameter.
            config: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            UID: Default Response

        Example:
            ```python
            sdk = client.sdks.create(
                api_uid="UakgbKJ5m9gl0JDMbcJqL",
            )
            ```
        """
        return self._post(
            "/v1/sdks",
            body=maybe_transform(
                {
                    "api_uid": api_uid,
                    "languages": languages,
                    "title": title,
                    "slug": slug,
                    "class_name": class_name,
                    "config": config,
                },
                sdk_create_params.SdkCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=UID,
        )

    def retrieve(
        self,
        uid: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> Sdk:
        """
        Get a single SDK by its uid. `targets` are the languages its config declares, which the next build builds. `current` (the version label per language a request without a version serves) and each version label’s `languages`, highest label first, are what is served, and can include a language a later config dropped: a version keeps the languages its builds produced. Also returns the `currentVersion` and `latestVersion` tags.

        Args:
            uid: Path parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            Sdk: Default Response

        Example:
            ```python
            sdk = client.sdks.retrieve(
                uid="UakgbKJ5m9gl0JDMbcJqL",
            )
            ```
        """
        if uid is None or (isinstance(uid, str) and not uid):
            raise ValueError(f"Expected a non-empty value for `uid` but received {uid!r}")
        return self._get(
            path_template("/v1/sdks/{uid}", **{"uid": uid}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=Sdk,
        )

    def update(
        self,
        uid: str,
        *,
        title: str | Omit = omit,
        slug: Slug | Omit = omit,
        is_private: bool | Omit = omit,
        config: str | Omit = omit,
        api_uid: Optional[Nanoid] | Omit = omit,
        api_version: object | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> SdkUpdateResponse:
        """
        Update SDK metadata, its linked API, or its JSON-string config. Targets using native GitHub delivery need separate repositories; delivery writes each package at the repository root. Sharing a repository across language targets in this SDK and using reserved promote branches are rejected before config saves. A `config` replaces the whole saved one, so send it complete: a language sent without its `destinations`, `promotion` and `publish` is unlinked from its repository, takes the team's policy for production and is no longer published.

        Args:
            uid: Path parameter.
            title: Body parameter.
            slug: Body parameter.
            is_private: Body parameter.
            config: Body parameter.
            api_uid: Body parameter.
            api_version: Removed. A request that carries it is refused with a 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            SdkUpdateResponse: Default Response

        Example:
            ```python
            sdk = client.sdks.update(
                uid="UakgbKJ5m9gl0JDMbcJqL",
            )
            ```
        """
        if uid is None or (isinstance(uid, str) and not uid):
            raise ValueError(f"Expected a non-empty value for `uid` but received {uid!r}")
        return self._patch(
            path_template("/v1/sdks/{uid}", **{"uid": uid}),
            body=maybe_transform(
                {
                    "title": title,
                    "slug": slug,
                    "is_private": is_private,
                    "config": config,
                    "api_uid": api_uid,
                    "api_version": api_version,
                },
                sdk_update_params.SdkUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=SdkUpdateResponse,
        )

    def delete(
        self,
        uid: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> SdkDeleteResponse:
        """
        Delete an SDK and every version it holds.

        Args:
            uid: Path parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            SdkDeleteResponse: Default Response

        Example:
            ```python
            sdk = client.sdks.delete(
                uid="UakgbKJ5m9gl0JDMbcJqL",
            )
            ```
        """
        if uid is None or (isinstance(uid, str) and not uid):
            raise ValueError(f"Expected a non-empty value for `uid` but received {uid!r}")
        return self._delete(
            path_template("/v1/sdks/{uid}", **{"uid": uid}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=SdkDeleteResponse,
        )

    def build(
        self,
        uid: str,
        *,
        version: str | Omit = omit,
        custom_code_ref: str | Omit = omit,
        languages: List[
            Literal[
                "typescript",
                "python",
                "cli",
                "csharp",
                "java",
                "ruby",
                "php",
                "go",
                "rust",
                "kotlin",
                "swift",
                "cpp",
                "dart",
            ]
        ]
        | Omit = omit,
        config: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> SdkBuildResponse:
        """
        Start a build with the SDK's saved config, or with the `config` sent. Every input is optional: `version` is the version of the linked API description to build (default: its latest version), `customCodeRef` the branch, tag or commit each language merges as custom code (default: each language's `scalar-next` branch), `languages` the languages to build (default: every language the config declares), and `config` a JSON-string config to build once in place of the saved one, without saving it. Git destinations in a sent `config` are ignored: each language keeps the one in the saved config, if any. A language the SDK does not have yet is not built from a sent `config`: add it to the saved config with `updateSdk` first. A successful build of a sent `config` ships like any other: for each language the saved config declares it becomes the version's active build, and unless that language's policy is `manual` (its saved `promotion`, else the team's policy for production) it can also become the current build and sync to the linked repository. An SDK whose config comes from a linked git repository refuses `config` with a 403. The response names the version built and `buildUid`, the build's uid in the SDK's history. A 503 means the custom code could not be read from GitHub and nothing was built; try again.

        Args:
            uid: Path parameter.
            version: Body parameter.
            custom_code_ref: Body parameter.
            languages: Body parameter.
            config: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            SdkBuildResponse: Default Response

        Example:
            ```python
            sdk = client.sdks.build(
                uid="UakgbKJ5m9gl0JDMbcJqL",
            )
            ```
        """
        if uid is None or (isinstance(uid, str) and not uid):
            raise ValueError(f"Expected a non-empty value for `uid` but received {uid!r}")
        return self._post(
            path_template("/v1/sdks/{uid}/build", **{"uid": uid}),
            body=maybe_transform(
                {
                    "version": version,
                    "custom_code_ref": custom_code_ref,
                    "languages": languages,
                    "config": config,
                },
                sdk_build_params.SdkBuildParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=SdkBuildResponse,
        )


class AsyncSdksResource(AsyncAPIResource):
    @cached_property
    def versions(self) -> AsyncVersionsResource:
        return AsyncVersionsResource(self._client)

    @cached_property
    def repositories(self) -> AsyncRepositoriesResource:
        return AsyncRepositoriesResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncSdksResourceWithRawResponse:
        return AsyncSdksResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSdksResourceWithStreamingResponse:
        return AsyncSdksResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        cursor: str | Omit = omit,
        namespace: Namespace | Omit = omit,
        slug: Slug | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> SdkListResponse:
        """
        List the SDKs on the team, a page of 50 at a time unless `limit` says otherwise: send the `nextCursor` of a page as `cursor` to get the next one. `namespace` and `slug` narrow the list to the SDKs that have them. `targets` are the languages its config declares, which the next build builds. `current` (the version label per language a request without a version serves) and each version label’s `languages`, highest label first, are what is served, and can include a language a later config dropped: a version keeps the languages its builds produced. Also returns the `currentVersion` and `latestVersion` tags.

        Args:
            cursor: The `nextCursor` of the previous page, to continue after it.
            namespace: Query parameter.
            slug: Query parameter.
            limit: Query parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            SdkListResponse: Default Response

        Example:
            ```python
            sdk = await client.sdks.list()
            ```
        """
        return await self._get(
            "/v1/sdks",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=await async_maybe_transform(
                    {"cursor": cursor, "namespace": namespace, "slug": slug, "limit": limit},
                    sdk_list_params.SdkListParams,
                ),
            ),
            cast_to=SdkListResponse,
        )

    async def create(
        self,
        *,
        api_uid: Nanoid,
        languages: List[
            Literal[
                "typescript",
                "python",
                "cli",
                "csharp",
                "java",
                "ruby",
                "php",
                "go",
                "rust",
                "kotlin",
                "swift",
                "cpp",
                "dart",
            ]
        ]
        | Omit = omit,
        title: str | Omit = omit,
        slug: Slug | Omit = omit,
        class_name: str | Omit = omit,
        config: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> UID:
        """
        Create an SDK from an existing API document on the team. Its current version must have content. Send languages or a config declaring targets; omit languages to derive them from config. SDK and target counts must fit the team plan. Config is a JSON string.

        Args:
            api_uid: Body parameter.
            languages: Languages to create. Defaults to the targets declared by config.
            title: Body parameter.
            slug: Body parameter.
            class_name: Body parameter.
            config: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            UID: Default Response

        Example:
            ```python
            sdk = await client.sdks.create(
                api_uid="UakgbKJ5m9gl0JDMbcJqL",
            )
            ```
        """
        return await self._post(
            "/v1/sdks",
            body=await async_maybe_transform(
                {
                    "api_uid": api_uid,
                    "languages": languages,
                    "title": title,
                    "slug": slug,
                    "class_name": class_name,
                    "config": config,
                },
                sdk_create_params.SdkCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=UID,
        )

    async def retrieve(
        self,
        uid: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> Sdk:
        """
        Get a single SDK by its uid. `targets` are the languages its config declares, which the next build builds. `current` (the version label per language a request without a version serves) and each version label’s `languages`, highest label first, are what is served, and can include a language a later config dropped: a version keeps the languages its builds produced. Also returns the `currentVersion` and `latestVersion` tags.

        Args:
            uid: Path parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            Sdk: Default Response

        Example:
            ```python
            sdk = await client.sdks.retrieve(
                uid="UakgbKJ5m9gl0JDMbcJqL",
            )
            ```
        """
        if uid is None or (isinstance(uid, str) and not uid):
            raise ValueError(f"Expected a non-empty value for `uid` but received {uid!r}")
        return await self._get(
            path_template("/v1/sdks/{uid}", **{"uid": uid}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=Sdk,
        )

    async def update(
        self,
        uid: str,
        *,
        title: str | Omit = omit,
        slug: Slug | Omit = omit,
        is_private: bool | Omit = omit,
        config: str | Omit = omit,
        api_uid: Optional[Nanoid] | Omit = omit,
        api_version: object | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> SdkUpdateResponse:
        """
        Update SDK metadata, its linked API, or its JSON-string config. Targets using native GitHub delivery need separate repositories; delivery writes each package at the repository root. Sharing a repository across language targets in this SDK and using reserved promote branches are rejected before config saves. A `config` replaces the whole saved one, so send it complete: a language sent without its `destinations`, `promotion` and `publish` is unlinked from its repository, takes the team's policy for production and is no longer published.

        Args:
            uid: Path parameter.
            title: Body parameter.
            slug: Body parameter.
            is_private: Body parameter.
            config: Body parameter.
            api_uid: Body parameter.
            api_version: Removed. A request that carries it is refused with a 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            SdkUpdateResponse: Default Response

        Example:
            ```python
            sdk = await client.sdks.update(
                uid="UakgbKJ5m9gl0JDMbcJqL",
            )
            ```
        """
        if uid is None or (isinstance(uid, str) and not uid):
            raise ValueError(f"Expected a non-empty value for `uid` but received {uid!r}")
        return await self._patch(
            path_template("/v1/sdks/{uid}", **{"uid": uid}),
            body=await async_maybe_transform(
                {
                    "title": title,
                    "slug": slug,
                    "is_private": is_private,
                    "config": config,
                    "api_uid": api_uid,
                    "api_version": api_version,
                },
                sdk_update_params.SdkUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=SdkUpdateResponse,
        )

    async def delete(
        self,
        uid: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> SdkDeleteResponse:
        """
        Delete an SDK and every version it holds.

        Args:
            uid: Path parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            SdkDeleteResponse: Default Response

        Example:
            ```python
            sdk = await client.sdks.delete(
                uid="UakgbKJ5m9gl0JDMbcJqL",
            )
            ```
        """
        if uid is None or (isinstance(uid, str) and not uid):
            raise ValueError(f"Expected a non-empty value for `uid` but received {uid!r}")
        return await self._delete(
            path_template("/v1/sdks/{uid}", **{"uid": uid}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=SdkDeleteResponse,
        )

    async def build(
        self,
        uid: str,
        *,
        version: str | Omit = omit,
        custom_code_ref: str | Omit = omit,
        languages: List[
            Literal[
                "typescript",
                "python",
                "cli",
                "csharp",
                "java",
                "ruby",
                "php",
                "go",
                "rust",
                "kotlin",
                "swift",
                "cpp",
                "dart",
            ]
        ]
        | Omit = omit,
        config: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> SdkBuildResponse:
        """
        Start a build with the SDK's saved config, or with the `config` sent. Every input is optional: `version` is the version of the linked API description to build (default: its latest version), `customCodeRef` the branch, tag or commit each language merges as custom code (default: each language's `scalar-next` branch), `languages` the languages to build (default: every language the config declares), and `config` a JSON-string config to build once in place of the saved one, without saving it. Git destinations in a sent `config` are ignored: each language keeps the one in the saved config, if any. A language the SDK does not have yet is not built from a sent `config`: add it to the saved config with `updateSdk` first. A successful build of a sent `config` ships like any other: for each language the saved config declares it becomes the version's active build, and unless that language's policy is `manual` (its saved `promotion`, else the team's policy for production) it can also become the current build and sync to the linked repository. An SDK whose config comes from a linked git repository refuses `config` with a 403. The response names the version built and `buildUid`, the build's uid in the SDK's history. A 503 means the custom code could not be read from GitHub and nothing was built; try again.

        Args:
            uid: Path parameter.
            version: Body parameter.
            custom_code_ref: Body parameter.
            languages: Body parameter.
            config: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            SdkBuildResponse: Default Response

        Example:
            ```python
            sdk = await client.sdks.build(
                uid="UakgbKJ5m9gl0JDMbcJqL",
            )
            ```
        """
        if uid is None or (isinstance(uid, str) and not uid):
            raise ValueError(f"Expected a non-empty value for `uid` but received {uid!r}")
        return await self._post(
            path_template("/v1/sdks/{uid}/build", **{"uid": uid}),
            body=await async_maybe_transform(
                {
                    "version": version,
                    "custom_code_ref": custom_code_ref,
                    "languages": languages,
                    "config": config,
                },
                sdk_build_params.SdkBuildParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=SdkBuildResponse,
        )


class SdksResourceWithRawResponse:
    def __init__(self, sdks: SdksResource) -> None:
        self._sdks = sdks

        self.list = to_raw_response_wrapper(
            sdks.list,
        )
        self.create = to_raw_response_wrapper(
            sdks.create,
        )
        self.retrieve = to_raw_response_wrapper(
            sdks.retrieve,
        )
        self.update = to_raw_response_wrapper(
            sdks.update,
        )
        self.delete = to_raw_response_wrapper(
            sdks.delete,
        )
        self.build = to_raw_response_wrapper(
            sdks.build,
        )

    @cached_property
    def versions(self) -> VersionsResourceWithRawResponse:
        return VersionsResourceWithRawResponse(self._sdks.versions)

    @cached_property
    def repositories(self) -> RepositoriesResourceWithRawResponse:
        return RepositoriesResourceWithRawResponse(self._sdks.repositories)


class AsyncSdksResourceWithRawResponse:
    def __init__(self, sdks: AsyncSdksResource) -> None:
        self._sdks = sdks

        self.list = async_to_raw_response_wrapper(
            sdks.list,
        )
        self.create = async_to_raw_response_wrapper(
            sdks.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            sdks.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            sdks.update,
        )
        self.delete = async_to_raw_response_wrapper(
            sdks.delete,
        )
        self.build = async_to_raw_response_wrapper(
            sdks.build,
        )

    @cached_property
    def versions(self) -> AsyncVersionsResourceWithRawResponse:
        return AsyncVersionsResourceWithRawResponse(self._sdks.versions)

    @cached_property
    def repositories(self) -> AsyncRepositoriesResourceWithRawResponse:
        return AsyncRepositoriesResourceWithRawResponse(self._sdks.repositories)


class SdksResourceWithStreamingResponse:
    def __init__(self, sdks: SdksResource) -> None:
        self._sdks = sdks

        self.list = to_streamed_response_wrapper(
            sdks.list,
        )
        self.create = to_streamed_response_wrapper(
            sdks.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            sdks.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            sdks.update,
        )
        self.delete = to_streamed_response_wrapper(
            sdks.delete,
        )
        self.build = to_streamed_response_wrapper(
            sdks.build,
        )

    @cached_property
    def versions(self) -> VersionsResourceWithStreamingResponse:
        return VersionsResourceWithStreamingResponse(self._sdks.versions)

    @cached_property
    def repositories(self) -> RepositoriesResourceWithStreamingResponse:
        return RepositoriesResourceWithStreamingResponse(self._sdks.repositories)


class AsyncSdksResourceWithStreamingResponse:
    def __init__(self, sdks: AsyncSdksResource) -> None:
        self._sdks = sdks

        self.list = async_to_streamed_response_wrapper(
            sdks.list,
        )
        self.create = async_to_streamed_response_wrapper(
            sdks.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            sdks.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            sdks.update,
        )
        self.delete = async_to_streamed_response_wrapper(
            sdks.delete,
        )
        self.build = async_to_streamed_response_wrapper(
            sdks.build,
        )

    @cached_property
    def versions(self) -> AsyncVersionsResourceWithStreamingResponse:
        return AsyncVersionsResourceWithStreamingResponse(self._sdks.versions)

    @cached_property
    def repositories(self) -> AsyncRepositoriesResourceWithStreamingResponse:
        return AsyncRepositoriesResourceWithStreamingResponse(self._sdks.repositories)
