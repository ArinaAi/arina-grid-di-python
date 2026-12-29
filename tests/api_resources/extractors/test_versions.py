# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestVersions:
    @smoke_case("extractors.versions.list:required", operation="list", path="/extractors/{extractor_id}/versions")
    def test_method_list(self) -> None:
        extractor_versions = client.extractors.versions.list(
            extractor_id="extractorId",
        )

    @smoke_case("extractors.versions.list:all", operation="list", path="/extractors/{extractor_id}/versions")
    def test_method_list_with_all_params(self) -> None:
        extractor_versions = client.extractors.versions.list(
            extractor_id="extractorId",
            x_api_version="2026-09-05",
        )

    @smoke_case(
        "extractors.versions.retrieve:required",
        operation="retrieve",
        path="/extractors/{extractor_id}/versions/{version}",
    )
    def test_method_retrieve(self) -> None:
        version = client.extractors.versions.retrieve(
            extractor_id="extractorId",
            version=1,
        )

    @smoke_case(
        "extractors.versions.retrieve:all", operation="retrieve", path="/extractors/{extractor_id}/versions/{version}"
    )
    def test_method_retrieve_with_all_params(self) -> None:
        version = client.extractors.versions.retrieve(
            extractor_id="extractorId",
            version=1,
            x_api_version="2026-09-05",
        )
