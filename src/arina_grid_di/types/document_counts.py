# File generated from our OpenAPI spec by Scalar. See README.md for details.

from .._models import BaseModel

__all__ = ["DocumentCounts"]


class DocumentCounts(BaseModel):
    """How many of a repository's documents are in each state."""

    total: int

    processing: int

    processed: int

    failed: int
