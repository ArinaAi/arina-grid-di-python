# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["RepositoryUpdateParams"]


class RepositoryUpdateParams(TypedDict, total=False):
    name: str
    """What to call it"""

    description: Optional[str]
    """What it holds, for your own use"""

    x_api_version: Annotated[str, PropertyInfo(alias="X-Api-Version")]
