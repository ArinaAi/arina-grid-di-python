# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import Union
from typing_extensions import TypeAlias

from .._models import BaseModel

from .extractor import Extractor

__all__ = ["ExtractorDeleteResponse", "UnionMember1"]


class UnionMember1(BaseModel):
    object: str

    id: str

    deleted: bool


ExtractorDeleteResponse: TypeAlias = Union[Extractor, UnionMember1]
