# File generated from our OpenAPI spec by Scalar. See README.md for details.

from .._models import BaseModel

__all__ = ["AnswerCoverage"]


class AnswerCoverage(BaseModel):
    """How far the repository's agent looked."""

    documents: int
    """Documents the question could be answered from"""

    checked: int
    """How many of them the agent looked into"""
