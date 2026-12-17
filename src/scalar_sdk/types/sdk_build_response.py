# File generated from our OpenAPI spec by Scalar. See README.md for details.

from pydantic import Field as FieldInfo

from .._models import BaseModel

from .shared.nanoid import Nanoid

__all__ = ["SdkBuildResponse"]


class SdkBuildResponse(BaseModel):
    build_uid: Nanoid = FieldInfo(alias="buildUid")

    version: str
