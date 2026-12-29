# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from typing_extensions import Annotated, Required, TypedDict
from ..._types import FileTypes, SequenceNotStr

from ..._utils import PropertyInfo

__all__ = ["DocumentAddParams"]


class DocumentAddParams(TypedDict, total=False):
    files: Required[SequenceNotStr[FileTypes]]
    """PDF files to add, one part per file under this name. They can have many pages. Up to 100 files, 15 MB each, 90 MB per request."""

    x_api_version: Annotated[str, PropertyInfo(alias="X-Api-Version")]
