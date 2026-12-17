# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Annotated, Literal, TypedDict

from .._utils import PropertyInfo

__all__ = ["ScalarDocPublishProjectParams"]


class ScalarDocPublishProjectParams(TypedDict, total=False):
    commit_sha: Annotated[Union[Literal[""], str], PropertyInfo(alias="commitSha")]

    upload_uid: Annotated[str, PropertyInfo(alias="uploadUid")]
    """Build the archive of an upload from `createDocsUpload` instead of the repository. An upload is published once, and sending the same request again returns the same publish, unless it failed or was cancelled. To publish again, open a new upload. When Scalar hosts the repository, a production publish also replaces the content of the tracked branch with the archive, and a preview leaves the branch alone. Not together with `commitSha`."""

    preview: bool

    config_path: Annotated[str, PropertyInfo(alias="configPath")]
    """The config file to build from, relative to the root of the repository or of the archive. For a repository it defaults to the path saved in the project's settings, otherwise to `scalar.config.json`."""
