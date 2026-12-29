"""Repository document helpers in arina_grid_di.lib: adding many documents and waiting for them."""

from __future__ import annotations

from itertools import chain, repeat

import httpx
import pytest

from arina_grid_di import ConflictError
from arina_grid_di.lib import (
    DocumentsTimeoutError,
    add_documents,
    add_documents_async,
    wait_for_documents,
    wait_for_documents_async,
)
from arina_grid_di.lib import batches as batches_module

FAST = {"interval": 0.001, "max_interval": 0.002}
PATH = "/repositories/rep_1/documents"


def listing(**statuses: str) -> httpx.Response:
    """The API's list of documents, given as ``name=status``."""
    documents = [
        {
            "object": "repository_document",
            "id": f"doc_{name}",
            "repositoryId": "rep_1",
            "name": f"{name}.pdf",
            "status": status,
            "failureMessage": "no pages" if status == "FAILED" else None,
            "createdAt": None,
            "updatedAt": None,
        }
        for name, status in statuses.items()
    ]
    return httpx.Response(200, json={"object": "list", "data": documents})


def polls(*answers: httpx.Response):
    """Answer successive polls; the last answer repeats forever."""
    sequence = chain(answers, repeat(answers[-1]))
    return lambda _request: next(sequence)


@pytest.fixture
def folder(tmp_path):
    for name in ("b.pdf", "a.PDF", "scan.png", "notes.txt"):
        (tmp_path / name).write_bytes(b"%PDF " + name.encode())
    (tmp_path / "older").mkdir()
    (tmp_path / "older" / "a.PDF").write_bytes(b"%PDF older")
    return tmp_path


@pytest.fixture
def adding(make_client):
    """A client whose repository takes what it is sent, and names it back."""

    def respond(request: httpx.Request) -> httpx.Response:
        names = [part["filename"].rsplit(".", 1)[0] for _, part in rec.parts_of(request)]
        return listing(**dict.fromkeys(names, "PROCESSING"))

    client, rec = make_client(respond)
    return client, rec


# Adding


def test_a_folder_is_added_by_its_pdf_files(adding, folder):
    client, rec = adding

    added = add_documents(client, "rep_1", folder)

    assert [document.name for document in added] == ["a.pdf", "b.pdf"]
    assert [(r.method, r.url.path) for r in rec.requests] == [("POST", PATH)]
    assert [(name, part["filename"], part["content_type"], part["data"]) for name, part in rec.parts_of(rec.last)] == [
        ("files", "a.PDF", "application/pdf", b"%PDF a.PDF"),
        ("files", "b.pdf", "application/pdf", b"%PDF b.pdf"),
    ]


def test_more_than_one_request_holds_is_split(adding, tmp_path):
    client, rec = adding
    for number in range(batches_module.MAX_BATCH_FILES + 1):
        (tmp_path / f"{number:03}.pdf").write_bytes(b"%PDF")

    added = add_documents(client, "rep_1", tmp_path)

    assert [len(rec.parts_of(request)) for request in rec.requests] == [batches_module.MAX_BATCH_FILES, 1]
    assert [document.name for document in added] == [f"{number:03}.pdf" for number in range(101)]


@pytest.mark.parametrize(
    ("names", "said"),
    [
        (["b.pdf", "scan.png"], r"scan\.png: unsupported type '\.png'; the API takes \.pdf$"),
        (["b.pdf", "a.PDF", "older/a.PDF"], r"one document of each name; given more than once: a\.PDF$"),
        ([], "no documents"),
    ],
)
def test_what_the_repository_would_refuse_is_not_sent(adding, folder, names, said):
    client, rec = adding
    with pytest.raises(ValueError, match=said):
        add_documents(client, "rep_1", [folder / name for name in names])
    assert not rec.requests


def test_a_file_over_the_limit_is_not_sent(adding, folder, monkeypatch):
    client, rec = adding
    monkeypatch.setattr(batches_module, "MAX_FILE_BYTES", 5)
    with pytest.raises(ValueError, match=r"a\.PDF: .* exceeds"):
        add_documents(client, "rep_1", folder)
    assert not rec.requests


def test_a_refusal_of_the_repository_is_raised(make_client, folder):
    refusal = {"detail": {"code": "duplicate_document", "message": "One of each name.", "names": ["a.PDF"]}}
    client, _ = make_client(lambda _request: httpx.Response(409, json=refusal))
    with pytest.raises(ConflictError) as raised:
        add_documents(client, "rep_1", folder)
    assert raised.value.body == refusal


# Waiting


def test_waits_until_no_document_is_processing(make_client):
    client, rec = make_client(
        polls(
            listing(a="PROCESSING", b="PROCESSING"),
            listing(a="PROCESSED", b="PROCESSING"),
            listing(a="PROCESSED", b="FAILED"),
        )
    )
    seen: list[list[str]] = []

    documents = wait_for_documents(
        client, "rep_1", timeout=5, on_poll=lambda polled: seen.append([d.status for d in polled]), **FAST
    )

    assert [(d.name, d.status, d.failure_message) for d in documents] == [
        ("a.pdf", "PROCESSED", None),
        ("b.pdf", "FAILED", "no pages"),
    ]
    assert seen == [["PROCESSING", "PROCESSING"], ["PROCESSED", "PROCESSING"], ["PROCESSED", "FAILED"]]
    assert [(r.method, r.url.path) for r in rec.requests] == [("GET", PATH)] * 3


def test_a_status_it_does_not_know_counts_as_still_going(make_client):
    client, rec = make_client(polls(listing(a="QUEUED"), listing(a="PROCESSED")))
    wait_for_documents(client, "rep_1", timeout=5, **FAST)
    assert len(rec.requests) == 2


def test_an_empty_repository_has_nothing_to_wait_for(make_client):
    client, rec = make_client(polls(listing()))
    assert wait_for_documents(client, "rep_1") == []
    assert len(rec.requests) == 1


def test_timeout_raises_with_the_documents(make_client):
    client, _ = make_client(polls(listing(a="PROCESSED", b="PROCESSING")))
    with pytest.raises(DocumentsTimeoutError, match=r"1 of 2 documents not processed after 0\.01s") as raised:
        wait_for_documents(client, "rep_1", timeout=0.01, **FAST)
    assert [d.name for d in raised.value.documents] == ["a.pdf", "b.pdf"]
    assert isinstance(raised.value, TimeoutError)


@pytest.mark.asyncio
async def test_the_async_twins(make_async_client, folder):
    client, rec = make_async_client(
        lambda request: listing(a="PROCESSING" if request.method == "POST" else "PROCESSED")
    )

    added = await add_documents_async(client, "rep_1", folder)
    documents = await wait_for_documents_async(client, "rep_1", timeout=5, **FAST)

    assert [d.status for d in added + documents] == ["PROCESSING", "PROCESSED"]
    assert [(r.method, r.url.path) for r in rec.requests] == [("POST", PATH), ("GET", PATH)]
