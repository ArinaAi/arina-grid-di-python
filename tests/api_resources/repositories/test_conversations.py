# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestConversations:
    @smoke_case(
        "repositories.conversations.list:required", operation="list", path="/repositories/{repository_id}/conversations"
    )
    def test_method_list(self) -> None:
        conversations = client.repositories.conversations.list(
            repository_id="repositoryId",
            limit=20,
        )

    @smoke_case(
        "repositories.conversations.list:all", operation="list", path="/repositories/{repository_id}/conversations"
    )
    def test_method_list_with_all_params(self) -> None:
        conversations = client.repositories.conversations.list(
            repository_id="repositoryId",
            limit=20,
            before="before",
            end_user_id="end_user_id",
            x_api_version="2026-09-05",
        )

    @smoke_case(
        "repositories.conversations.retrieve:required",
        operation="retrieve",
        path="/repositories/{repository_id}/conversations/{conversation_id}",
    )
    def test_method_retrieve(self) -> None:
        conversation = client.repositories.conversations.retrieve(
            repository_id="repositoryId",
            conversation_id="conversationId",
            limit=50,
        )

    @smoke_case(
        "repositories.conversations.retrieve:all",
        operation="retrieve",
        path="/repositories/{repository_id}/conversations/{conversation_id}",
    )
    def test_method_retrieve_with_all_params(self) -> None:
        conversation = client.repositories.conversations.retrieve(
            repository_id="repositoryId",
            conversation_id="conversationId",
            limit=50,
            before="before",
            end_user_id="end_user_id",
            x_api_version="2026-09-05",
        )

    @smoke_case(
        "repositories.conversations.delete:required",
        operation="delete",
        path="/repositories/{repository_id}/conversations/{conversation_id}",
    )
    def test_method_delete(self) -> None:
        client.repositories.conversations.delete(
            repository_id="repositoryId",
            conversation_id="conversationId",
        )

    @smoke_case(
        "repositories.conversations.delete:all",
        operation="delete",
        path="/repositories/{repository_id}/conversations/{conversation_id}",
    )
    def test_method_delete_with_all_params(self) -> None:
        client.repositories.conversations.delete(
            repository_id="repositoryId",
            conversation_id="conversationId",
            end_user_id="end_user_id",
            x_api_version="2026-09-05",
        )
