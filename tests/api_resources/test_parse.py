# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestParse:
    @smoke_case("parse.createRun:required", operation="createRun", path="/parse_runs")
    def test_method_create_run(self) -> None:
        parse = client.parse.create_run(
            file=b"file",
            config='{"config": {"includeTextLines": false}}',
        )

    @smoke_case("parse.createRun:all", operation="createRun", path="/parse_runs")
    def test_method_create_run_with_all_params(self) -> None:
        parse = client.parse.create_run(
            file=b"file",
            config='{"config": {"includeTextLines": false}}',
            x_api_version="2026-09-05",
        )

    @smoke_case("parse.retrieveRun:required", operation="retrieveRun", path="/parse_runs/{run_id}")
    def test_method_retrieve_run(self) -> None:
        parse = client.parse.retrieve_run(
            run_id="runId",
        )

    @smoke_case("parse.retrieveRun:all", operation="retrieveRun", path="/parse_runs/{run_id}")
    def test_method_retrieve_run_with_all_params(self) -> None:
        parse = client.parse.retrieve_run(
            run_id="runId",
            x_api_version="2026-09-05",
        )

    @smoke_case("parse.listRunPage:required", operation="listRunPage", path="/parse_runs/{run_id}/page")
    def test_method_list_run_page(self) -> None:
        parse = client.parse.list_run_page(
            run_id="runId",
        )

    @smoke_case("parse.listRunPage:all", operation="listRunPage", path="/parse_runs/{run_id}/page")
    def test_method_list_run_page_with_all_params(self) -> None:
        parse = client.parse.list_run_page(
            run_id="runId",
            x_api_version="2026-09-05",
        )

    @smoke_case("parse.createBatch:required", operation="createBatch", path="/parse_runs/batches")
    def test_method_create_batch(self) -> None:
        parse = client.parse.create_batch(
            files=[b"file"],
            config='{"config": {"includeTextLines": false}}',
        )

    @smoke_case("parse.createBatch:all", operation="createBatch", path="/parse_runs/batches")
    def test_method_create_batch_with_all_params(self) -> None:
        parse = client.parse.create_batch(
            files=[b"file"],
            config='{"config": {"includeTextLines": false}}',
            x_api_version="2026-09-05",
        )

    @smoke_case("parse.retrieveBatch:required", operation="retrieveBatch", path="/parse_runs/batches/{batch_id}")
    def test_method_retrieve_batch(self) -> None:
        parse = client.parse.retrieve_batch(
            batch_id="batchId",
        )

    @smoke_case("parse.retrieveBatch:all", operation="retrieveBatch", path="/parse_runs/batches/{batch_id}")
    def test_method_retrieve_batch_with_all_params(self) -> None:
        parse = client.parse.retrieve_batch(
            batch_id="batchId",
            x_api_version="2026-09-05",
        )
