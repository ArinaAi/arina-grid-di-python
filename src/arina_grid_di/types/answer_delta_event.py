# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["AnswerDeltaEvent"]


class AnswerDeltaEvent(BaseModel):
    """The next piece of the answer's text."""

    type: Literal["delta"]

    text: str
