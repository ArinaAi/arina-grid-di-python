# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from typing_extensions import Annotated, Required, TypedDict

from ..._utils import PropertyInfo

__all__ = ["ConversationDeleteParams"]


class ConversationDeleteParams(TypedDict, total=False):
    repository_id: Required[str]
    """The repository's `id`, `rep_…`"""

    end_user_id: Annotated[str, PropertyInfo(alias="endUserId")]
    """The `endUserId` it was started with, if any"""

    x_api_version: Annotated[str, PropertyInfo(alias="X-Api-Version")]
