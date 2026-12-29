# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import List, Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["Conversation"]


class Conversation(BaseModel):
    """One of the caller's conversations in a repository."""

    object: str

    id: str

    title: str
    """The first question, shortened"""

    created_at: str = FieldInfo(alias="createdAt")
    """RFC 3339 UTC"""

    updated_at: str = FieldInfo(alias="updatedAt")
    """RFC 3339 UTC; when its last answer was kept"""

    document_ids: Optional[List[str]] = FieldInfo(alias="documentIds", default=None)
    """The documents its first question was asked on; null for all"""
