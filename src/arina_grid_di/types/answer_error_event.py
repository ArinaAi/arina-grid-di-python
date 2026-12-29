# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["AnswerErrorEvent"]


class AnswerErrorEvent(BaseModel):
    """The answer broke off; the text so far is not a whole answer."""

    type: Literal["error"]

    code: str
    """answer_cut_short or answer_empty; open string"""

    message: str

    answer_id: Optional[str] = FieldInfo(alias="answerId", default=None)
    """Its id in the conversation; null when it was not saved"""

    conversation_id: Optional[str] = FieldInfo(alias="conversationId", default=None)
    """The conversation the question went into; null when there is none"""
