# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import List, Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["AnswerSource"]


class AnswerSource(BaseModel):
    """One passage given with an answer: the same in an answer, its events and a conversation."""

    id: int
    """Its number within the answer, as `used` names it"""

    document_id: Optional[str] = FieldInfo(alias="documentId", default=None)
    """Null when the name is not that of a document the question was asked on"""

    document_name: str = FieldInfo(alias="documentName")

    pages: List[int]
    """Where it stands, or for words that were not found where the agent said; empty when the page is not known"""

    kind: str
    """text, table, figure or page; open string"""

    passage: Optional[str] = None
    """The words themselves, a table's rows as text, as a rule CSV; a long passage ends in `[truncated]`. Null when no text is held for it."""

    found: Optional[str] = None
    """Whether the words an agent quoted were found in the document, capitals, spacing and quote marks aside: page (on the page it named), other_page (on the page in `pages` instead), loosely (only the letters and digits agree) or not_found (they could not be confirmed); open string. Null for a passage taken from the document itself."""

    items: Optional[List[int]] = None
    """For an answer that is a list, the numbers of the items it supports"""

    document_removed: bool = FieldInfo(alias="documentRemoved")
    """Whether the document has since been deleted from the repository"""
