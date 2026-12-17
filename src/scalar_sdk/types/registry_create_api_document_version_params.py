# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from typing_extensions import Annotated, Required, TypedDict

from .._utils import PropertyInfo

from .version import Version

__all__ = ["RegistryCreateAPIDocumentVersionParams"]


class RegistryCreateAPIDocumentVersionParams(TypedDict, total=False):
    namespace: Required[str]

    version: Required[Version]

    document: Required[str]

    force: bool

    is_current: Annotated[bool, PropertyInfo(alias="isCurrent")]
    """Make this the current version of the document or, for a tagged version such as `1.0.0-beta`, of that tag only. Defaults to true; send false to add the version without making it current. Either way, linked SDKs build a new untagged version, and those builds can become current and sync to their repositories."""
