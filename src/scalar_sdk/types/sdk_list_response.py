# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import List, Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

from .sdk import Sdk

__all__ = ["SdkListResponse"]


class SdkListResponse(BaseModel):
    data: List[Sdk]

    has_more: bool = FieldInfo(alias="hasMore")

    next_cursor: Optional[str] = FieldInfo(alias="nextCursor", default=None)
    """Send as `cursor` to get the next page. Null when this is the last page."""
