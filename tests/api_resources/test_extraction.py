# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestExtraction:
    @smoke_case("extraction.createExtractRun:required", operation="createExtractRun", path="/extract_runs")
    def test_method_create_extract_run(self) -> None:
        extraction = client.extraction.create_extract_run(
            file=b"file",
            config='{"config": {"jsonSchema": {"type": "object", "properties": {"invoiceNumber": {"type": ["string", "null"]}, "invoiceTotal": {"type": ["number", "null"], "description": "Total amount due"}}}, "citationsEnabled": true}}',
        )

    @smoke_case("extraction.createExtractRun:all", operation="createExtractRun", path="/extract_runs")
    def test_method_create_extract_run_with_all_params(self) -> None:
        extraction = client.extraction.create_extract_run(
            file=b"file",
            config='{"config": {"jsonSchema": {"type": "object", "properties": {"invoiceNumber": {"type": ["string", "null"]}, "invoiceTotal": {"type": ["number", "null"], "description": "Total amount due"}}}, "citationsEnabled": true}}',
            x_api_version="2026-09-05",
        )

    @smoke_case("extraction.retrieveExtractRun:required", operation="retrieveExtractRun", path="/extract_runs/{run_id}")
    def test_method_retrieve_extract_run(self) -> None:
        extraction = client.extraction.retrieve_extract_run(
            run_id="runId",
        )

    @smoke_case("extraction.retrieveExtractRun:all", operation="retrieveExtractRun", path="/extract_runs/{run_id}")
    def test_method_retrieve_extract_run_with_all_params(self) -> None:
        extraction = client.extraction.retrieve_extract_run(
            run_id="runId",
            x_api_version="2026-09-05",
        )

    @smoke_case(
        "extraction.listExtractRunPage:required", operation="listExtractRunPage", path="/extract_runs/{run_id}/page"
    )
    def test_method_list_extract_run_page(self) -> None:
        extraction = client.extraction.list_extract_run_page(
            run_id="runId",
        )

    @smoke_case("extraction.listExtractRunPage:all", operation="listExtractRunPage", path="/extract_runs/{run_id}/page")
    def test_method_list_extract_run_page_with_all_params(self) -> None:
        extraction = client.extraction.list_extract_run_page(
            run_id="runId",
            x_api_version="2026-09-05",
        )

    @smoke_case("extraction.createExtractBatch:required", operation="createExtractBatch", path="/extract_runs/batches")
    def test_method_create_extract_batch(self) -> None:
        extraction = client.extraction.create_extract_batch(
            files=[b"file"],
            config='{"config": {"jsonSchema": {"type": "object", "properties": {"invoiceNumber": {"type": ["string", "null"]}, "invoiceTotal": {"type": ["number", "null"], "description": "Total amount due"}}}, "citationsEnabled": true}}',
        )

    @smoke_case("extraction.createExtractBatch:all", operation="createExtractBatch", path="/extract_runs/batches")
    def test_method_create_extract_batch_with_all_params(self) -> None:
        extraction = client.extraction.create_extract_batch(
            files=[b"file"],
            config='{"config": {"jsonSchema": {"type": "object", "properties": {"invoiceNumber": {"type": ["string", "null"]}, "invoiceTotal": {"type": ["number", "null"], "description": "Total amount due"}}}, "citationsEnabled": true}}',
            x_api_version="2026-09-05",
        )

    @smoke_case(
        "extraction.retrieveExtractBatch:required",
        operation="retrieveExtractBatch",
        path="/extract_runs/batches/{batch_id}",
    )
    def test_method_retrieve_extract_batch(self) -> None:
        extraction = client.extraction.retrieve_extract_batch(
            batch_id="batchId",
        )

    @smoke_case(
        "extraction.retrieveExtractBatch:all", operation="retrieveExtractBatch", path="/extract_runs/batches/{batch_id}"
    )
    def test_method_retrieve_extract_batch_with_all_params(self) -> None:
        extraction = client.extraction.retrieve_extract_batch(
            batch_id="batchId",
            x_api_version="2026-09-05",
        )
