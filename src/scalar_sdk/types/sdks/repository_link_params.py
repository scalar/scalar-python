# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from typing_extensions import Annotated, Literal, Required, TypedDict

from ..._utils import PropertyInfo

__all__ = ["RepositoryLinkParams"]


class RepositoryLinkParams(TypedDict, total=False):
    language: Required[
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

    repository_id: Required[Annotated[int, PropertyInfo(alias="repositoryId")]]

    base_branch: Annotated[str, PropertyInfo(alias="baseBranch")]
    """Release promote branch, which cannot be a platform-managed one such as scalar-next or scalar-generated; omit to keep the branch the config declares, or `main` when it declares none or a platform-managed one."""

    promotion: Literal["automatic", "manual"]
    """Controls when a build becomes current and syncs to GitHub. The target follows the team's production policy unless it sets its own; a value equal to the team's is not stored. Omit to keep the current setting."""

    prerelease_type: Annotated[str, PropertyInfo(alias="prereleaseType")]
