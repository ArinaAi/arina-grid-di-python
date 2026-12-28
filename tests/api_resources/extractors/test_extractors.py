# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestExtractors:
    @smoke_case("extractors.create:required", operation="create", path="/extractors")
    def test_method_create(self) -> None:
        extractor = client.extractors.create(
            name="Invoice — EU vendors",
            description=None,
            config={
                "jsonSchema": {"type": "object", "properties": {"invoiceTotal": {"type": ["number", "null"]}}},
                "citationsEnabled": True,
            },
            metadata=None,
        )

    @smoke_case("extractors.create:all", operation="create", path="/extractors")
    def test_method_create_with_all_params(self) -> None:
        extractor = client.extractors.create(
            name="Invoice — EU vendors",
            description=None,
            config={
                "jsonSchema": {"type": "object", "properties": {"invoiceTotal": {"type": ["number", "null"]}}},
                "citationsEnabled": True,
            },
            metadata=None,
            x_api_version="2026-09-05",
        )

    @smoke_case("extractors.list:required", operation="list", path="/extractors")
    def test_method_list(self) -> None:
        extractors = client.extractors.list()

    @smoke_case("extractors.list:all", operation="list", path="/extractors")
    def test_method_list_with_all_params(self) -> None:
        extractors = client.extractors.list(
            status="ACTIVE",
            x_api_version="2026-09-05",
        )

    @smoke_case("extractors.retrieve:required", operation="retrieve", path="/extractors/{extractor_id}")
    def test_method_retrieve(self) -> None:
        extractor = client.extractors.retrieve(
            extractor_id="extractorId",
        )

    @smoke_case("extractors.retrieve:all", operation="retrieve", path="/extractors/{extractor_id}")
    def test_method_retrieve_with_all_params(self) -> None:
        extractor = client.extractors.retrieve(
            extractor_id="extractorId",
            x_api_version="2026-09-05",
        )

    @smoke_case("extractors.update:required", operation="update", path="/extractors/{extractor_id}")
    def test_method_update(self) -> None:
        extractor = client.extractors.update(
            extractor_id="extractorId",
            name=None,
            description=None,
            config=None,
            metadata=None,
            version=None,
        )

    @smoke_case("extractors.update:all", operation="update", path="/extractors/{extractor_id}")
    def test_method_update_with_all_params(self) -> None:
        extractor = client.extractors.update(
            extractor_id="extractorId",
            name=None,
            description=None,
            config=None,
            metadata=None,
            version=None,
            x_api_version="2026-09-05",
        )

    @smoke_case("extractors.delete:required", operation="delete", path="/extractors/{extractor_id}")
    def test_method_delete(self) -> None:
        extractor = client.extractors.delete(
            extractor_id="extractorId",
            permanent=False,
        )

    @smoke_case("extractors.delete:all", operation="delete", path="/extractors/{extractor_id}")
    def test_method_delete_with_all_params(self) -> None:
        extractor = client.extractors.delete(
            extractor_id="extractorId",
            permanent=False,
            x_api_version="2026-09-05",
        )
