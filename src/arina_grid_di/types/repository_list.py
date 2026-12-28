# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import List

from .._models import BaseModel

from .repository import Repository

__all__ = ["RepositoryList"]


class RepositoryList(BaseModel):
    """``GET /repositories`` response."""

    object: str

    data: List[Repository]
