# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["ConversationListParams"]


class ConversationListParams(TypedDict, total=False):
    limit: int
    """How many to return"""

    before: str
    """For the next page: the `nextBefore` of the one you have, as it came"""

    end_user_id: Annotated[str, PropertyInfo(alias="endUserId")]
    """Your own id for one of your users, as sent with the questions: lists that person's conversations. Without it, the ones asked without it."""

    x_api_version: Annotated[str, PropertyInfo(alias="X-Api-Version")]
