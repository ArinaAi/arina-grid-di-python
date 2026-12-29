# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestRepositories:
    @smoke_case("repositories.create:required", operation="create", path="/repositories")
    def test_method_create(self) -> None:
        repository = client.repositories.create(
            name="Supplier contracts",
            description="Signed agreements and their amendments",
        )

    @smoke_case("repositories.create:all", operation="create", path="/repositories")
    def test_method_create_with_all_params(self) -> None:
        repository = client.repositories.create(
            name="Supplier contracts",
            description="Signed agreements and their amendments",
            x_api_version="2026-09-05",
        )

    @smoke_case("repositories.list:required", operation="list", path="/repositories")
    def test_method_list(self) -> None:
        repositories = client.repositories.list()

    @smoke_case("repositories.list:all", operation="list", path="/repositories")
    def test_method_list_with_all_params(self) -> None:
        repositories = client.repositories.list(
            x_api_version="2026-09-05",
        )

    @smoke_case("repositories.retrieve:required", operation="retrieve", path="/repositories/{repository_id}")
    def test_method_retrieve(self) -> None:
        repository = client.repositories.retrieve(
            repository_id="repositoryId",
        )

    @smoke_case("repositories.retrieve:all", operation="retrieve", path="/repositories/{repository_id}")
    def test_method_retrieve_with_all_params(self) -> None:
        repository = client.repositories.retrieve(
            repository_id="repositoryId",
            x_api_version="2026-09-05",
        )

    @smoke_case("repositories.update:required", operation="update", path="/repositories/{repository_id}")
    def test_method_update(self) -> None:
        repository = client.repositories.update(
            repository_id="repositoryId",
            name="Supplier contracts 2026",
        )

    @smoke_case("repositories.update:all", operation="update", path="/repositories/{repository_id}")
    def test_method_update_with_all_params(self) -> None:
        repository = client.repositories.update(
            repository_id="repositoryId",
            name="Supplier contracts 2026",
            description="",
            x_api_version="2026-09-05",
        )

    @smoke_case("repositories.delete:required", operation="delete", path="/repositories/{repository_id}")
    def test_method_delete(self) -> None:
        client.repositories.delete(
            repository_id="repositoryId",
        )

    @smoke_case("repositories.delete:all", operation="delete", path="/repositories/{repository_id}")
    def test_method_delete_with_all_params(self) -> None:
        client.repositories.delete(
            repository_id="repositoryId",
            x_api_version="2026-09-05",
        )

    @smoke_case("repositories.ask:required", operation="ask", path="/repositories/{repository_id}/ask")
    def test_method_ask(self) -> None:
        repository = client.repositories.ask(
            repository_id="repositoryId",
            question="What notice period applies to termination?",
        )

    @smoke_case("repositories.ask:all", operation="ask", path="/repositories/{repository_id}/ask")
    def test_method_ask_with_all_params(self) -> None:
        repository = client.repositories.ask(
            repository_id="repositoryId",
            question="What notice period applies to termination?",
            document_ids=[""],
            conversation_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            end_user_id="x",
            agent=False,
            x_api_version="2026-09-05",
        )

    @smoke_case(
        "repositories.askStream:required", operation="askStream", path="/repositories/{repository_id}/ask#stream"
    )
    def test_method_ask_stream(self) -> None:
        stream = client.repositories.ask_stream(
            repository_id="repositoryId",
            question="What notice period applies to termination?",
        )

        for answer_event in stream:
            print(answer_event)

    @smoke_case("repositories.askStream:all", operation="askStream", path="/repositories/{repository_id}/ask#stream")
    def test_method_ask_stream_with_all_params(self) -> None:
        stream = client.repositories.ask_stream(
            repository_id="repositoryId",
            question="What notice period applies to termination?",
            document_ids=[""],
            conversation_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            end_user_id="x",
            agent=False,
            x_api_version="2026-09-05",
        )

        for answer_event in stream:
            print(answer_event)
