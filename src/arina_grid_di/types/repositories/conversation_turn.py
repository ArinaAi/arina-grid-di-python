# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import List, Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel

from ..answer_source import AnswerSource

__all__ = ["ConversationTurn"]


class ConversationTurn(BaseModel):
    """One question and its answer, as kept when the answer ended."""

    answer_id: str = FieldInfo(alias="answerId")

    question: str

    answer: str

    status: Optional[str] = None
    """complete, cut_short (it broke off or had no text) or stopped (the event stream was closed before its end; `answer` is the text so far); open string"""

    asked_at: Optional[str] = FieldInfo(alias="askedAt", default=None)
    """RFC 3339 UTC"""

    answered_at: Optional[str] = FieldInfo(alias="answeredAt", default=None)
    """RFC 3339 UTC"""

    document_ids: Optional[List[str]] = FieldInfo(alias="documentIds", default=None)
    """The documents asked; null for all"""

    sources: List[AnswerSource]

    used: Optional[List[int]] = None
    """Ids of the sources the answer used; empty for none, null when not known"""
