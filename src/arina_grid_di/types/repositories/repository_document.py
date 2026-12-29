# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["RepositoryDocument"]


class RepositoryDocument(BaseModel):
    """One document of a repository and its state."""

    object: str

    id: str
    """Document identifier"""

    repository_id: str = FieldInfo(alias="repositoryId")

    name: str
    """Its file name, unique within the repository"""

    status: str
    """PROCESSING, PROCESSED or FAILED; open string"""

    failure_message: Optional[str] = FieldInfo(alias="failureMessage", default=None)
    """Why a FAILED document could not be processed, null for any other. For people to read; its wording may change."""

    created_at: Optional[str] = FieldInfo(alias="createdAt", default=None)
    """RFC 3339 UTC"""

    updated_at: Optional[str] = FieldInfo(alias="updatedAt", default=None)
    """RFC 3339 UTC"""
