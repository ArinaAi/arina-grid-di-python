# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import List, Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel

from .conversation_turn import ConversationTurn

__all__ = ["ConversationTurns"]


class ConversationTurns(BaseModel):
    """``GET /repositories/{id}/conversations/{conversationId}``: its turns, oldest first."""

    object: str

    id: str

    turns: List[ConversationTurn]

    next_before: Optional[str] = FieldInfo(alias="nextBefore", default=None)
    """`before` for older turns, or null"""
