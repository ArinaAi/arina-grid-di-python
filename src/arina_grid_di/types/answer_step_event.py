# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import Dict, Optional, TYPE_CHECKING
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["AnswerStepEvent"]


class AnswerStepEvent(BaseModel):
    """Something the repository's agent did, only with `agent: true`. For showing its progress: each `kind` has only the fields named with it, and fields not listed here, such as a call's `arguments`, may change."""

    type: Literal["step"]

    turn: int
    """Counts the agent's replies, from 1; 0 on a retry, after which the count starts again"""

    kind: str
    """thought (`text`), call (`id`, `tool`: it uses one), result (`id`, `tool`, `seconds`: what it gave) or retry (it starts again); open string"""

    text: Optional[str] = None
    """What it thought, in its own words"""

    tool: Optional[str] = None

    id: Optional[str] = None
    """The same on a call and its result"""

    seconds: Optional[float] = None

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, object] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> object: ...

    else:
        __pydantic_extra__: Dict[str, object]
