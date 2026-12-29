"""A repository's documents: add many at once within the request limits, and wait until they are processed."""

from __future__ import annotations

from collections import Counter
from collections.abc import Callable
from pathlib import Path
from typing import TYPE_CHECKING

from .batches import (
    DEFAULT_BATCH_INTERVAL,
    DEFAULT_BATCH_MAX_INTERVAL,
    DEFAULT_BATCH_TIMEOUT,
    Documents,
    _plan,
    _submit,
    _submit_async,
)
from .polling import _poll, _poll_async

if TYPE_CHECKING:
    from .._client import ArinaDocumentIntelligenceAPI, AsyncArinaDocumentIntelligenceAPI
    from ..types.repositories.repository_document import RepositoryDocument

    OnPoll = Callable[[list[RepositoryDocument]], None]

#: What a repository keeps, by file suffix.
_TYPES = {".pdf": "application/pdf"}

#: Statuses after which a document no longer changes.
_FINISHED = frozenset({"PROCESSED", "FAILED"})


class DocumentsTimeoutError(TimeoutError):
    """Some documents were not processed within ``timeout`` seconds. They keep going server-side."""

    def __init__(self, documents: list[RepositoryDocument], timeout: float) -> None:
        self.documents = documents
        self.timeout = timeout
        waiting = sum(document.status not in _FINISHED for document in documents)
        super().__init__(
            f"{waiting} of {len(documents)} documents not processed after {timeout:g}s; they keep going server-side"
        )


# Adding


def _groups(documents: Documents) -> list[list[Path]]:
    """The requests to send. A repository holds one document of each name, so a name may come only once."""
    groups = _plan(documents, _TYPES)
    names = Counter(path.name for group in groups for path in group)
    repeated = sorted(name for name, times in names.items() if times > 1)
    if repeated:
        raise ValueError(f"a repository holds one document of each name; given more than once: {', '.join(repeated)}")
    return groups


def add_documents(
    client: ArinaDocumentIntelligenceAPI, repository_id: str, documents: Documents
) -> list[RepositoryDocument]:
    """``POST /repositories/{repository_id}/documents``, once per group of files that fits the limits.

    Every file is checked before anything is sent: :class:`ValueError` names one that is not a PDF, is
    too large, or shares its name with another. Each request is taken or refused whole, so after an
    error the documents of the requests before it are in the repository.

    Args:
        documents: A directory (the PDF files in it, not recursive), a file, or an iterable of files.

    Returns:
        The documents added, in order. They are processed in the background: :func:`wait_for_documents`.
    """
    added: list[RepositoryDocument] = []
    for group in _groups(documents):
        added += _submit(client.repositories.documents.add, group, repository_id=repository_id).data
    return added


async def add_documents_async(
    client: AsyncArinaDocumentIntelligenceAPI, repository_id: str, documents: Documents
) -> list[RepositoryDocument]:
    """Async :func:`add_documents`."""
    added: list[RepositoryDocument] = []
    for group in _groups(documents):
        added += (await _submit_async(client.repositories.documents.add, group, repository_id=repository_id)).data
    return added


# Waiting


def _finished(on_poll: OnPoll | None) -> Callable[[list[RepositoryDocument]], list[RepositoryDocument] | None]:
    def check(documents: list[RepositoryDocument]) -> list[RepositoryDocument] | None:
        if on_poll is not None:
            on_poll(documents)
        return documents if all(document.status in _FINISHED for document in documents) else None

    return check


def wait_for_documents(
    client: ArinaDocumentIntelligenceAPI,
    repository_id: str,
    *,
    timeout: float = DEFAULT_BATCH_TIMEOUT,
    interval: float = DEFAULT_BATCH_INTERVAL,
    max_interval: float = DEFAULT_BATCH_MAX_INTERVAL,
    on_poll: OnPoll | None = None,
) -> list[RepositoryDocument]:
    """Poll ``GET /repositories/{repository_id}/documents`` until each is ``PROCESSED`` or ``FAILED``.

    Args:
        timeout: Overall seconds before :class:`DocumentsTimeoutError`.
        interval: First delay between polls; grows 1.5x per poll up to ``max_interval``.
        on_poll: Called with the documents after every poll, for progress.

    Returns:
        Every document of the repository. A ``FAILED`` one is not raised; its ``failure_message`` says why.
    """
    return _poll(
        lambda: client.repositories.documents.list(repository_id).data,
        timeout=timeout,
        interval=interval,
        max_interval=max_interval,
        check=_finished(on_poll),
        timed_out=DocumentsTimeoutError,
    )


async def wait_for_documents_async(
    client: AsyncArinaDocumentIntelligenceAPI,
    repository_id: str,
    *,
    timeout: float = DEFAULT_BATCH_TIMEOUT,
    interval: float = DEFAULT_BATCH_INTERVAL,
    max_interval: float = DEFAULT_BATCH_MAX_INTERVAL,
    on_poll: OnPoll | None = None,
) -> list[RepositoryDocument]:
    """Async :func:`wait_for_documents`."""

    async def fetch() -> list[RepositoryDocument]:
        return (await client.repositories.documents.list(repository_id)).data

    return await _poll_async(
        fetch,
        timeout=timeout,
        interval=interval,
        max_interval=max_interval,
        check=_finished(on_poll),
        timed_out=DocumentsTimeoutError,
    )
