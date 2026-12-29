# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import Union
from typing_extensions import Annotated, TypeAlias

from .._utils import PropertyInfo

from .answer_step_event import AnswerStepEvent
from .answer_sources_event import AnswerSourcesEvent
from .answer_delta_event import AnswerDeltaEvent
from .answer_done_event import AnswerDoneEvent
from .answer_error_event import AnswerErrorEvent

__all__ = ["AnswerEvent"]

AnswerEvent: TypeAlias = Annotated[
    Union[AnswerStepEvent, AnswerSourcesEvent, AnswerDeltaEvent, AnswerDoneEvent, AnswerErrorEvent],
    PropertyInfo(discriminator="type"),
]
