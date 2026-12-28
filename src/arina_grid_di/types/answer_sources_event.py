# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import List
from typing_extensions import Literal

from .._models import BaseModel

from .answer_source import AnswerSource

__all__ = ["AnswerSourcesEvent"]


class AnswerSourcesEvent(BaseModel):
    """The passages of the answer, once, before its text."""

    type: Literal["sources"]

    sources: List[AnswerSource]
    """Every passage the answer was written from, `used` naming the ones it rests on. With `agent`, every passage it quotes, `found` saying whether it was confirmed."""
