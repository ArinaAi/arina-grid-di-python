"""Repositories: what adding files and asking send, and what comes back from the two forms of an answer."""

from __future__ import annotations

import json

import httpx
import pytest

from arina_grid_di import (
    ArinaDocumentIntelligenceAPI,
    AsyncArinaDocumentIntelligenceAPI,
    ConflictError,
    InternalServerError,
)

from .conftest import API_KEY, BASE_URL, Recorder

ASK = "/repositories/rep_1/ask"
DOCUMENT = {
    "object": "repository_document",
    "id": "doc_1",
    "repositoryId": "rep_1",
    "name": "master_agreement.pdf",
    "status": "PROCESSING",
    "failureMessage": None,
    "createdAt": "2026-12-01T09:00:00Z",
    "updatedAt": "2026-12-01T09:00:00Z",
}
SOURCE = {
    "id": 1,
    "documentId": "doc_1",
    "documentName": "master_agreement.pdf",
    "pages": [7],
    "kind": "text",
    "passage": "thirty (30) days' written notice",
    "found": None,
    "items": None,
    "documentRemoved": False,
}
ANSWER = {
    "object": "answer",
    "answerId": "8812",
    "conversationId": "conv_1",
    "status": "complete",
    "answer": "30 days.",
    "output": None,
    "sources": [SOURCE],
    "used": [1],
    "coverage": None,
}
EVENTS = [
    {"type": "step", "turn": 1, "kind": "thought", "text": "Look in the agreement."},
    {"type": "sources", "sources": [SOURCE]},
    {"type": "delta", "text": "30 "},
    {"type": "delta", "text": "days."},
    {
        "type": "done",
        "status": "complete",
        "output": None,
        "used": [1],
        "coverage": None,
        "answerId": "8812",
        "conversationId": "conv_1",
    },
]
STREAM = "".join(f"event: {event['type']}\ndata: {json.dumps(event)}\n\n" for event in EVENTS)


def _client(responder, **options) -> tuple[ArinaDocumentIntelligenceAPI, Recorder]:
    """A client with its own defaults for retries and timeouts, which the shared fixture sets."""
    recorder = Recorder(responder)
    http_client = httpx.Client(transport=httpx.MockTransport(recorder))
    return ArinaDocumentIntelligenceAPI(
        api_key=API_KEY, base_url=BASE_URL, http_client=http_client, **options
    ), recorder


def _answers(_request: httpx.Request) -> httpx.Response:
    return httpx.Response(200, json=ANSWER)


def _streams(_request: httpx.Request) -> httpx.Response:
    return httpx.Response(200, text=STREAM, headers={"content-type": "text/event-stream"})


def test_documents_are_sent_as_repeated_files_parts(tmp_path):
    paths = [tmp_path / "master_agreement.pdf", tmp_path / "amendment_2.pdf"]
    for path in paths:
        path.write_bytes(b"%PDF-1.4 " + path.name.encode())
    client, sent = _client(lambda _request: httpx.Response(202, json={"object": "list", "data": [DOCUMENT]}))

    added = client.repositories.documents.add("rep_1", files=paths)

    parts = Recorder.parts_of(sent.last)
    assert [(name, part["filename"]) for name, part in parts] == [("files", path.name) for path in paths]
    assert {part["content_type"] for _name, part in parts} == {"application/pdf"}
    assert (added.data[0].id, added.data[0].status) == ("doc_1", "PROCESSING")


def test_ask_gives_the_whole_answer_with_its_sources():
    client, sent = _client(_answers)

    answer = client.repositories.ask("rep_1", question="What notice period applies?", conversation_id="conv_1")

    assert sent.last.url.path == ASK
    assert sent.last.headers["accept"] == "application/json"
    assert sent.last_json() == {"question": "What notice period applies?", "conversationId": "conv_1"}
    assert (answer.answer, answer.conversation_id, answer.used) == ("30 days.", "conv_1", [1])
    assert (answer.sources[0].document_name, answer.sources[0].pages) == ("master_agreement.pdf", [7])


def test_ask_stream_gives_each_event_as_its_own_type():
    client, sent = _client(_streams)

    with client.repositories.ask_stream("rep_1", question="What notice period applies?", agent=True) as stream:
        events = list(stream)

    assert sent.last.url.raw_path == ASK.encode()
    assert sent.last.headers["accept"] == "text/event-stream"
    assert sent.last_json() == {"question": "What notice period applies?", "agent": True}
    assert [type(event).__name__ for event in events] == [
        "AnswerStepEvent",
        "AnswerSourcesEvent",
        "AnswerDeltaEvent",
        "AnswerDeltaEvent",
        "AnswerDoneEvent",
    ]
    assert "".join(event.text for event in events if event.type == "delta") == "30 days."
    assert events[-1].conversation_id == "conv_1"


@pytest.mark.asyncio
async def test_the_async_client_asks_in_both_forms():
    def respond(request: httpx.Request) -> httpx.Response:
        return _streams(request) if request.headers["accept"] == "text/event-stream" else _answers(request)

    http_client = httpx.AsyncClient(transport=httpx.MockTransport(respond))
    async with AsyncArinaDocumentIntelligenceAPI(api_key=API_KEY, base_url=BASE_URL, http_client=http_client) as client:
        answer = await client.repositories.ask("rep_1", question="q")
        stream = await client.repositories.ask_stream("rep_1", question="q")
        kinds = [event.type async for event in stream]

    assert answer.answer == "30 days."
    assert kinds == ["step", "sources", "delta", "delta", "done"]


@pytest.mark.parametrize("method", ["ask", "ask_stream"])
def test_a_question_is_sent_once_and_waits_ten_minutes(method):
    # Each try of a question is worked and counted again.
    client, sent = _client(lambda _request: httpx.Response(502, json={"detail": {"code": "answer_failed"}}))

    with pytest.raises(InternalServerError):
        getattr(client.repositories, method)("rep_1", question="q")

    assert len(sent.requests) == 1
    assert sent.last.extensions["timeout"]["read"] == 600
    assert sent.last.extensions["timeout"]["connect"] == 5


@pytest.mark.parametrize("method", ["ask", "ask_stream"])
def test_a_timeout_of_the_caller_wins(method):
    respond = _answers if method == "ask" else _streams
    client, sent = _client(respond, timeout=20)
    getattr(client.repositories, method)("rep_1", question="q")
    assert sent.last.extensions["timeout"]["read"] == 20

    client, sent = _client(respond)
    getattr(client.repositories, method)("rep_1", question="q", timeout=30)
    assert sent.last.extensions["timeout"]["read"] == 30


def test_a_final_refusal_is_not_sent_again():
    refusal = {"detail": {"code": "repository_full", "message": "This repository is full."}}
    client, sent = _client(lambda _request: httpx.Response(409, json=refusal, headers={"X-Should-Retry": "false"}))

    with pytest.raises(ConflictError) as raised:
        client.repositories.documents.add("rep_1", files=[("a.pdf", b"%PDF", "application/pdf")])

    assert raised.value.body == refusal
    assert len(sent.requests) == 1
