# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import Dict, List, Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

from .answer_source import AnswerSource
from .answer_coverage import AnswerCoverage

__all__ = ["Answer"]


class Answer(BaseModel):
    """``POST /repositories/{id}/ask``: the answer in one piece."""

    object: str

    answer_id: Optional[str] = FieldInfo(alias="answerId", default=None)
    """Its id in the conversation; null when it was not saved"""

    conversation_id: Optional[str] = FieldInfo(alias="conversationId", default=None)
    """The conversation the question went into; null when there is none"""

    status: str
    """complete; open string"""

    answer: str
    """The answer as Markdown text. For a form that has no text `answer` of its own, the object in `output` written as JSON."""

    output: Optional[Dict[str, object]] = None
    """With `agent`, the answer as an object, in the form the question gave. When it gave none: `{answer, differs, statements: [{says, document, page, quote}]}`, `differs` true when the documents give different versions. Wherever it names a `document` and a `quote`, `found` and `source` (the id in `sources`) are set and `page` is corrected; only those quotes are checked and listed in `sources`. Null for a quick answer."""

    sources: List[AnswerSource]
    """Every passage the answer was written from, `used` naming the ones it rests on. With `agent`, every passage it quotes, `found` saying whether it was confirmed."""

    used: Optional[List[int]] = None
    """Ids of the sources the answer used; empty for none, null when not known. With `agent`, of every quote, also one whose `found` is not_found."""

    coverage: Optional[AnswerCoverage] = None
    """With `agent`; null otherwise"""
