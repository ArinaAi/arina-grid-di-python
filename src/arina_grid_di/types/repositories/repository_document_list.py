# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import List

from ..._models import BaseModel

from .repository_document import RepositoryDocument

__all__ = ["RepositoryDocumentList"]


class RepositoryDocumentList(BaseModel):
    """``GET /repositories/{id}/documents``: every document. After adding some, those alone."""

    object: str

    data: List[RepositoryDocument]
