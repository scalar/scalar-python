# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

from .shared.namespace import Namespace
from .slug import Slug

__all__ = ["SdkListParams"]


class SdkListParams(TypedDict, total=False):
    cursor: str
    """The `nextCursor` of the previous page, to continue after it."""

    namespace: Namespace

    slug: Slug

    limit: int
