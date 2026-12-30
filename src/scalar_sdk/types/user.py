# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import List, Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

from .shared.nanoid import Nanoid
from .shared.timestamp import Timestamp
from .teams.email import Email
from .team_summary import TeamSummary
from .teams.role import Role

__all__ = ["User"]


class User(BaseModel):
    uid: Nanoid

    created_at: Timestamp = FieldInfo(alias="createdAt")

    updated_at: Timestamp = FieldInfo(alias="updatedAt")

    email: Email

    theme: Optional[str] = None

    has_github: bool = FieldInfo(alias="hasGithub")

    teams: List[TeamSummary]

    active_team_id: Optional[str] = FieldInfo(alias="activeTeamId", default=None)
    """The team a new sign-in by the user starts in. It can differ from `teamUid`, the team this token acts in."""

    team_uid: Nanoid = FieldInfo(alias="teamUid")
    """The team this token acts in."""

    role: Optional[Role] = None
    """The role this token acts with in `teamUid`: the role of the member, lowered to what the scopes of the token allow."""
