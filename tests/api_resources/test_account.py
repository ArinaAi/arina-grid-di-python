# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestAccount:
    @smoke_case("account.whoAmI:required", operation="whoAmI", path="/me")
    def test_method_who_am_i(self) -> None:
        account = client.account.who_am_i()

    @smoke_case("account.whoAmI:all", operation="whoAmI", path="/me")
    def test_method_who_am_i_with_all_params(self) -> None:
        account = client.account.who_am_i(
            x_api_version="2026-09-05",
        )
