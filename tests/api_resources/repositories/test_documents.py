# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestDocuments:
    @smoke_case("repositories.documents.add:required", operation="add", path="/repositories/{repository_id}/documents")
    def test_method_add(self) -> None:
        repository_documents = client.repositories.documents.add(
            repository_id="repositoryId",
            files=[b"file"],
        )

    @smoke_case("repositories.documents.add:all", operation="add", path="/repositories/{repository_id}/documents")
    def test_method_add_with_all_params(self) -> None:
        repository_documents = client.repositories.documents.add(
            repository_id="repositoryId",
            files=[b"file"],
            x_api_version="2026-09-05",
        )

    @smoke_case(
        "repositories.documents.list:required", operation="list", path="/repositories/{repository_id}/documents"
    )
    def test_method_list(self) -> None:
        repository_documents = client.repositories.documents.list(
            repository_id="repositoryId",
        )

    @smoke_case("repositories.documents.list:all", operation="list", path="/repositories/{repository_id}/documents")
    def test_method_list_with_all_params(self) -> None:
        repository_documents = client.repositories.documents.list(
            repository_id="repositoryId",
            x_api_version="2026-09-05",
        )

    @smoke_case(
        "repositories.documents.delete:required",
        operation="delete",
        path="/repositories/{repository_id}/documents/{document_id}",
    )
    def test_method_delete(self) -> None:
        client.repositories.documents.delete(
            repository_id="repositoryId",
            document_id="documentId",
        )

    @smoke_case(
        "repositories.documents.delete:all",
        operation="delete",
        path="/repositories/{repository_id}/documents/{document_id}",
    )
    def test_method_delete_with_all_params(self) -> None:
        client.repositories.documents.delete(
            repository_id="repositoryId",
            document_id="documentId",
            x_api_version="2026-09-05",
        )

    @smoke_case(
        "repositories.documents.download:required",
        operation="download",
        path="/repositories/{repository_id}/documents/{document_id}/file",
    )
    def test_method_download(self) -> None:
        document = client.repositories.documents.download(
            repository_id="repositoryId",
            document_id="documentId",
        )

    @smoke_case(
        "repositories.documents.download:all",
        operation="download",
        path="/repositories/{repository_id}/documents/{document_id}/file",
    )
    def test_method_download_with_all_params(self) -> None:
        document = client.repositories.documents.download(
            repository_id="repositoryId",
            document_id="documentId",
            x_api_version="2026-09-05",
        )
