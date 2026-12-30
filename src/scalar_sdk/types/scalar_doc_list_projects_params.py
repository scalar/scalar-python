# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["ScalarDocListProjectsParams"]


class ScalarDocListProjectsParams(TypedDict, total=False):
    cursor: str
    """The `nextCursor` of the previous page, to continue after it."""

    limit: int
