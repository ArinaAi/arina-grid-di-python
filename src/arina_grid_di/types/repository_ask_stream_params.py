# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Annotated, Required, TypedDict
from .._types import SequenceNotStr

from .._utils import PropertyInfo

__all__ = ["RepositoryAskStreamParams"]


class RepositoryAskStreamParams(TypedDict, total=False):
    question: Required[str]
    """What to ask, in plain words"""

    document_ids: Annotated[Optional[SequenceNotStr[str]], PropertyInfo(alias="documentIds")]
    """Answer only from these documents of the repository. Absent means every processed document."""

    conversation_id: Annotated[Optional[str], PropertyInfo(alias="conversationId")]
    """Keep the question in this conversation. With `agent` its last six complete turns are read with the question; without it the question is answered on its own. Absent starts a new conversation; the answer carries its id."""

    end_user_id: Annotated[Optional[str], PropertyInfo(alias="endUserId")]
    """Your own id for the person asking, when several people ask through your application. Each has their own conversations; send the same id to continue, list, read or delete them."""

    agent: Optional[bool]
    """Have the repository's agent answer the question: it sees what the documents are, searches, opens the ones that matter and gives the exact words it rests on. The answer also comes as an object, in `output`; a form for it can be given in the question. In the event stream each step comes as a `step` event before the sources."""

    x_api_version: Annotated[str, PropertyInfo(alias="X-Api-Version")]
