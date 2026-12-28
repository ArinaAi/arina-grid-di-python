# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import Dict, List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

from .answer_coverage import AnswerCoverage

__all__ = ["AnswerDoneEvent"]


class AnswerDoneEvent(BaseModel):
    """The answer is complete. The fields are those of the JSON answer."""

    type: Literal["done"]

    status: str
    """complete; open string"""

    output: Optional[Dict[str, object]] = None
    """With `agent`, the answer as an object, in the form the question gave. When it gave none: `{answer, differs, statements: [{says, document, page, quote}]}`, `differs` true when the documents give different versions. Wherever it names a `document` and a `quote`, `found` and `source` (the id in `sources`) are set and `page` is corrected; only those quotes are checked and listed in `sources`. Null for a quick answer."""

    used: Optional[List[int]] = None
    """Ids of the sources the answer used; empty for none, null when not known. With `agent`, of every quote, also one whose `found` is not_found."""

    coverage: Optional[AnswerCoverage] = None
    """With `agent`; null otherwise"""

    answer_id: Optional[str] = FieldInfo(alias="answerId", default=None)
    """Its id in the conversation; null when it was not saved"""

    conversation_id: Optional[str] = FieldInfo(alias="conversationId", default=None)
    """The conversation the question went into; null when there is none"""
