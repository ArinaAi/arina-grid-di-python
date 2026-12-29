# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

from .document_counts import DocumentCounts

__all__ = ["Repository"]


class Repository(BaseModel):
    """A repository with its document counts."""

    object: str

    id: str
    """Repository identifier, prefixed 'rep_'"""

    name: str

    description: Optional[str] = None

    retention: str
    """infinite: kept until you delete it; open string"""

    document_counts: DocumentCounts = FieldInfo(alias="documentCounts")
    """How many of a repository's documents are in each state."""

    created_at: str = FieldInfo(alias="createdAt")
    """RFC 3339 UTC"""

    updated_at: str = FieldInfo(alias="updatedAt")
    """RFC 3339 UTC"""
