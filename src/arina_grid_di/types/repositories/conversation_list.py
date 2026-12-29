# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import List, Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel

from .conversation import Conversation

__all__ = ["ConversationList"]


class ConversationList(BaseModel):
    """``GET /repositories/{id}/conversations``: newest activity first."""

    object: str

    data: List[Conversation]

    next_before: Optional[str] = FieldInfo(alias="nextBefore", default=None)
    """`before` for the next page, or null"""
