# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

import httpx

from typing import Optional
from ..._types import SequenceNotStr

from ..._types import Body, Omit, Query, Headers, NotGiven, NoneType, omit, not_given
from ..._utils import is_given, path_template, maybe_transform, async_maybe_transform, strip_not_given
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ..._constants import DEFAULT_TIMEOUT
from ..._streaming import Stream, AsyncStream
from .documents import (
    DocumentsResource,
    AsyncDocumentsResource,
    DocumentsResourceWithRawResponse,
    AsyncDocumentsResourceWithRawResponse,
    DocumentsResourceWithStreamingResponse,
    AsyncDocumentsResourceWithStreamingResponse,
)
from .conversations import (
    ConversationsResource,
    AsyncConversationsResource,
    ConversationsResourceWithRawResponse,
    AsyncConversationsResourceWithRawResponse,
    ConversationsResourceWithStreamingResponse,
    AsyncConversationsResourceWithStreamingResponse,
)
from ...types.repository import Repository
from ...types import (
    repository_create_params,
    repository_update_params,
    repository_ask_params,
    repository_ask_stream_params,
)
from ...types.repository_list import RepositoryList
from ...types.answer import Answer
from ...types.repository_ask_stream_response import RepositoryAskStreamResponse

__all__ = ["RepositoriesResource", "AsyncRepositoriesResource"]

ASK_TIMEOUT = httpx.Timeout(600, connect=5.0)


class RepositoriesResource(SyncAPIResource):
    @cached_property
    def documents(self) -> DocumentsResource:
        return DocumentsResource(self._client)

    @cached_property
    def conversations(self) -> ConversationsResource:
        return ConversationsResource(self._client)

    @cached_property
    def with_raw_response(self) -> RepositoriesResourceWithRawResponse:
        return RepositoriesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> RepositoriesResourceWithStreamingResponse:
        return RepositoriesResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        name: str,
        description: Optional[str] | Omit = omit,
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> Repository:
        """
        Create an empty repository. Two can have the same name; the `id` tells them apart. An organisation holds up to 100.

        Needs the `documents:write` scope.

        Args:
            name: What to call it
            description: What it holds, for your own use
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            Repository: The new repository.

        Example:
            ```python
            repository = client.repositories.create(
                name="Supplier contracts",
                description="Signed agreements and their amendments",
            )
            ```
        """
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        return self._post(
            "/repositories",
            body=maybe_transform(
                {
                    "name": name,
                    "description": description,
                },
                repository_create_params.RepositoryCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=Repository,
        )

    def list(
        self,
        *,
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> RepositoryList:
        """
        Every repository of your organisation, newest first, each with its document counts. The list comes whole, without pages.

        Needs the `documents:read` scope.

        Args:
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            RepositoryList: The repositories.

        Example:
            ```python
            repositories = client.repositories.list()
            ```
        """
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        return self._get(
            "/repositories",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=RepositoryList,
        )

    def retrieve(
        self,
        repository_id: str,
        *,
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> Repository:
        """
        One repository. `documentCounts` says how many of its documents are still being processed, so one call can tell you when all of them are ready.

        Needs the `documents:read` scope.

        Args:
            repository_id: The repository's `id`, `rep_…`
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            Repository: The repository.

        Example:
            ```python
            repository = client.repositories.retrieve(
                repository_id="repositoryId",
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        return self._get(
            path_template("/repositories/{repository_id}", **{"repository_id": repository_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=Repository,
        )

    def update(
        self,
        repository_id: str,
        *,
        name: str | Omit = omit,
        description: Optional[str] | Omit = omit,
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> Repository:
        """
        Change its name, its description or both. A field you leave out stays as it is; `description: null` removes the description.

        Needs the `documents:write` scope.

        Args:
            repository_id: The repository's `id`, `rep_…`
            name: What to call it
            description: What it holds, for your own use
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            Repository: The repository as it is now.

        Example:
            ```python
            repository = client.repositories.update(
                repository_id="repositoryId",
                name="Supplier contracts 2026",
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        return self._patch(
            path_template("/repositories/{repository_id}", **{"repository_id": repository_id}),
            body=maybe_transform(
                {
                    "name": name,
                    "description": description,
                },
                repository_update_params.RepositoryUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=Repository,
        )

    def delete(
        self,
        repository_id: str,
        *,
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """
        Delete a repository with its documents and its conversations, for good. After a `502` or `503`, send the request again: it deletes what is left.

        Needs the `documents:delete` scope.

        Args:
            repository_id: The repository's `id`, `rep_…`
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            Deleted.

        Example:
            ```python
            client.repositories.delete(
                repository_id="repositoryId",
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/repositories/{repository_id}", **{"repository_id": repository_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )

    def ask(
        self,
        repository_id: str,
        *,
        question: str,
        document_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        conversation_id: Optional[str] | Omit = omit,
        end_user_id: Optional[str] | Omit = omit,
        agent: Optional[bool] | Omit = omit,
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> Answer:
        """
        Answer a question from the repository's `PROCESSED` documents, or from the ones in `documentIds`, up to 20. The answer is one JSON object.

        A JSON answer sends nothing until it is whole. Most take seconds; one from the agent can take minutes, so give your client a timeout of 600 seconds. When the documents do not answer the question, the answer says so.

        **Ask your documents**, in the introduction, explains the agent, the events and follow-up questions.

        Needs the `ask` scope.

        Args:
            repository_id: The repository's `id`, `rep_…`
            question: What to ask, in plain words
            document_ids: Answer only from these documents of the repository. Absent means every processed document.
            conversation_id: Keep the question in this conversation. With `agent` its last six complete turns are read with the question; without it the question is answered on its own. Absent starts a new conversation; the answer carries its id.
            end_user_id: Your own id for the person asking, when several people ask through your application. Each has their own conversations; send the same id to continue, list, read or delete them.
            agent: Have the repository's agent answer the question: it sees what the documents are, searches, opens the ones that matter and gives the exact words it rests on. The answer also comes as an object, in `output`; a form for it can be given in the question. In the event stream each step comes as a `step` event before the sources.
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count, and this operation's own, for this request.

        Returns:
            Answer: The answer, with its sources.

        Example:
            ```python
            repository = client.repositories.ask(
                repository_id="repositoryId",
                question="What notice period applies to termination?",
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        return self._post(
            path_template("/repositories/{repository_id}/ask", **{"repository_id": repository_id}),
            body=maybe_transform(
                {
                    "question": question,
                    "document_ids": document_ids,
                    "conversation_id": conversation_id,
                    "end_user_id": end_user_id,
                    "agent": agent,
                },
                repository_ask_params.RepositoryAskParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=ASK_TIMEOUT
                if not is_given(timeout) and self._client.timeout == DEFAULT_TIMEOUT
                else timeout,
                max_retries=max_retries
                if is_given(max_retries)
                else (not_given if self._client._max_retries_given else 0),
            ),
            cast_to=Answer,
        )

    def ask_stream(
        self,
        repository_id: str,
        *,
        question: str,
        document_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        conversation_id: Optional[str] | Omit = omit,
        end_user_id: Optional[str] | Omit = omit,
        agent: Optional[bool] | Omit = omit,
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> Stream[RepositoryAskStreamResponse]:
        """
        The same question and answer, sent as it is written: `step` events while the agent works, then `sources`, the text in `delta` pieces, and `done`. An `error` event means the answer broke off.

        Needs the `ask` scope.

        Args:
            repository_id: The repository's `id`, `rep_…`
            question: What to ask, in plain words
            document_ids: Answer only from these documents of the repository. Absent means every processed document.
            conversation_id: Keep the question in this conversation. With `agent` its last six complete turns are read with the question; without it the question is answered on its own. Absent starts a new conversation; the answer carries its id.
            end_user_id: Your own id for the person asking, when several people ask through your application. Each has their own conversations; send the same id to continue, list, read or delete them.
            agent: Have the repository's agent answer the question: it sees what the documents are, searches, opens the ones that matter and gives the exact words it rests on. The answer also comes as an object, in `output`; a form for it can be given in the question. In the event stream each step comes as a `step` event before the sources.
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count, and this operation's own, for this request.

        Returns:
            Stream[RepositoryAskStreamResponse]: The events of the answer.

        Example:
            ```python
            stream = client.repositories.ask_stream(
                repository_id="repositoryId",
                question="What notice period applies to termination?",
            )

            for answer_event in stream:
                print(answer_event)
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        extra_headers = {"Accept": "text/event-stream", **(extra_headers or {})}
        return self._post(
            path_template("/repositories/{repository_id}/ask#stream", **{"repository_id": repository_id}),
            body=maybe_transform(
                {
                    "question": question,
                    "document_ids": document_ids,
                    "conversation_id": conversation_id,
                    "end_user_id": end_user_id,
                    "agent": agent,
                },
                repository_ask_stream_params.RepositoryAskStreamParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=ASK_TIMEOUT
                if not is_given(timeout) and self._client.timeout == DEFAULT_TIMEOUT
                else timeout,
                max_retries=max_retries
                if is_given(max_retries)
                else (not_given if self._client._max_retries_given else 0),
            ),
            cast_to=RepositoryAskStreamResponse,
            stream=True,
            stream_cls=Stream[RepositoryAskStreamResponse],
        )


class AsyncRepositoriesResource(AsyncAPIResource):
    @cached_property
    def documents(self) -> AsyncDocumentsResource:
        return AsyncDocumentsResource(self._client)

    @cached_property
    def conversations(self) -> AsyncConversationsResource:
        return AsyncConversationsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncRepositoriesResourceWithRawResponse:
        return AsyncRepositoriesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncRepositoriesResourceWithStreamingResponse:
        return AsyncRepositoriesResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        name: str,
        description: Optional[str] | Omit = omit,
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> Repository:
        """
        Create an empty repository. Two can have the same name; the `id` tells them apart. An organisation holds up to 100.

        Needs the `documents:write` scope.

        Args:
            name: What to call it
            description: What it holds, for your own use
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            Repository: The new repository.

        Example:
            ```python
            repository = await client.repositories.create(
                name="Supplier contracts",
                description="Signed agreements and their amendments",
            )
            ```
        """
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        return await self._post(
            "/repositories",
            body=await async_maybe_transform(
                {
                    "name": name,
                    "description": description,
                },
                repository_create_params.RepositoryCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=Repository,
        )

    async def list(
        self,
        *,
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> RepositoryList:
        """
        Every repository of your organisation, newest first, each with its document counts. The list comes whole, without pages.

        Needs the `documents:read` scope.

        Args:
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            RepositoryList: The repositories.

        Example:
            ```python
            repositories = await client.repositories.list()
            ```
        """
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        return await self._get(
            "/repositories",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=RepositoryList,
        )

    async def retrieve(
        self,
        repository_id: str,
        *,
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> Repository:
        """
        One repository. `documentCounts` says how many of its documents are still being processed, so one call can tell you when all of them are ready.

        Needs the `documents:read` scope.

        Args:
            repository_id: The repository's `id`, `rep_…`
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            Repository: The repository.

        Example:
            ```python
            repository = await client.repositories.retrieve(
                repository_id="repositoryId",
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        return await self._get(
            path_template("/repositories/{repository_id}", **{"repository_id": repository_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=Repository,
        )

    async def update(
        self,
        repository_id: str,
        *,
        name: str | Omit = omit,
        description: Optional[str] | Omit = omit,
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> Repository:
        """
        Change its name, its description or both. A field you leave out stays as it is; `description: null` removes the description.

        Needs the `documents:write` scope.

        Args:
            repository_id: The repository's `id`, `rep_…`
            name: What to call it
            description: What it holds, for your own use
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            Repository: The repository as it is now.

        Example:
            ```python
            repository = await client.repositories.update(
                repository_id="repositoryId",
                name="Supplier contracts 2026",
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        return await self._patch(
            path_template("/repositories/{repository_id}", **{"repository_id": repository_id}),
            body=await async_maybe_transform(
                {
                    "name": name,
                    "description": description,
                },
                repository_update_params.RepositoryUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=Repository,
        )

    async def delete(
        self,
        repository_id: str,
        *,
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """
        Delete a repository with its documents and its conversations, for good. After a `502` or `503`, send the request again: it deletes what is left.

        Needs the `documents:delete` scope.

        Args:
            repository_id: The repository's `id`, `rep_…`
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            Deleted.

        Example:
            ```python
            await client.repositories.delete(
                repository_id="repositoryId",
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/repositories/{repository_id}", **{"repository_id": repository_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )

    async def ask(
        self,
        repository_id: str,
        *,
        question: str,
        document_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        conversation_id: Optional[str] | Omit = omit,
        end_user_id: Optional[str] | Omit = omit,
        agent: Optional[bool] | Omit = omit,
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> Answer:
        """
        Answer a question from the repository's `PROCESSED` documents, or from the ones in `documentIds`, up to 20. The answer is one JSON object.

        A JSON answer sends nothing until it is whole. Most take seconds; one from the agent can take minutes, so give your client a timeout of 600 seconds. When the documents do not answer the question, the answer says so.

        **Ask your documents**, in the introduction, explains the agent, the events and follow-up questions.

        Needs the `ask` scope.

        Args:
            repository_id: The repository's `id`, `rep_…`
            question: What to ask, in plain words
            document_ids: Answer only from these documents of the repository. Absent means every processed document.
            conversation_id: Keep the question in this conversation. With `agent` its last six complete turns are read with the question; without it the question is answered on its own. Absent starts a new conversation; the answer carries its id.
            end_user_id: Your own id for the person asking, when several people ask through your application. Each has their own conversations; send the same id to continue, list, read or delete them.
            agent: Have the repository's agent answer the question: it sees what the documents are, searches, opens the ones that matter and gives the exact words it rests on. The answer also comes as an object, in `output`; a form for it can be given in the question. In the event stream each step comes as a `step` event before the sources.
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count, and this operation's own, for this request.

        Returns:
            Answer: The answer, with its sources.

        Example:
            ```python
            repository = await client.repositories.ask(
                repository_id="repositoryId",
                question="What notice period applies to termination?",
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        return await self._post(
            path_template("/repositories/{repository_id}/ask", **{"repository_id": repository_id}),
            body=await async_maybe_transform(
                {
                    "question": question,
                    "document_ids": document_ids,
                    "conversation_id": conversation_id,
                    "end_user_id": end_user_id,
                    "agent": agent,
                },
                repository_ask_params.RepositoryAskParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=ASK_TIMEOUT
                if not is_given(timeout) and self._client.timeout == DEFAULT_TIMEOUT
                else timeout,
                max_retries=max_retries
                if is_given(max_retries)
                else (not_given if self._client._max_retries_given else 0),
            ),
            cast_to=Answer,
        )

    async def ask_stream(
        self,
        repository_id: str,
        *,
        question: str,
        document_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        conversation_id: Optional[str] | Omit = omit,
        end_user_id: Optional[str] | Omit = omit,
        agent: Optional[bool] | Omit = omit,
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AsyncStream[RepositoryAskStreamResponse]:
        """
        The same question and answer, sent as it is written: `step` events while the agent works, then `sources`, the text in `delta` pieces, and `done`. An `error` event means the answer broke off.

        Needs the `ask` scope.

        Args:
            repository_id: The repository's `id`, `rep_…`
            question: What to ask, in plain words
            document_ids: Answer only from these documents of the repository. Absent means every processed document.
            conversation_id: Keep the question in this conversation. With `agent` its last six complete turns are read with the question; without it the question is answered on its own. Absent starts a new conversation; the answer carries its id.
            end_user_id: Your own id for the person asking, when several people ask through your application. Each has their own conversations; send the same id to continue, list, read or delete them.
            agent: Have the repository's agent answer the question: it sees what the documents are, searches, opens the ones that matter and gives the exact words it rests on. The answer also comes as an object, in `output`; a form for it can be given in the question. In the event stream each step comes as a `step` event before the sources.
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count, and this operation's own, for this request.

        Returns:
            AsyncStream[RepositoryAskStreamResponse]: The events of the answer.

        Example:
            ```python
            stream = await client.repositories.ask_stream(
                repository_id="repositoryId",
                question="What notice period applies to termination?",
            )

            async for answer_event in stream:
                print(answer_event)
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        extra_headers = {"Accept": "text/event-stream", **(extra_headers or {})}
        return await self._post(
            path_template("/repositories/{repository_id}/ask#stream", **{"repository_id": repository_id}),
            body=await async_maybe_transform(
                {
                    "question": question,
                    "document_ids": document_ids,
                    "conversation_id": conversation_id,
                    "end_user_id": end_user_id,
                    "agent": agent,
                },
                repository_ask_stream_params.RepositoryAskStreamParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=ASK_TIMEOUT
                if not is_given(timeout) and self._client.timeout == DEFAULT_TIMEOUT
                else timeout,
                max_retries=max_retries
                if is_given(max_retries)
                else (not_given if self._client._max_retries_given else 0),
            ),
            cast_to=RepositoryAskStreamResponse,
            stream=True,
            stream_cls=AsyncStream[RepositoryAskStreamResponse],
        )


class RepositoriesResourceWithRawResponse:
    def __init__(self, repositories: RepositoriesResource) -> None:
        self._repositories = repositories

        self.create = to_raw_response_wrapper(
            repositories.create,
        )
        self.list = to_raw_response_wrapper(
            repositories.list,
        )
        self.retrieve = to_raw_response_wrapper(
            repositories.retrieve,
        )
        self.update = to_raw_response_wrapper(
            repositories.update,
        )
        self.delete = to_raw_response_wrapper(
            repositories.delete,
        )
        self.ask = to_raw_response_wrapper(
            repositories.ask,
        )
        self.ask_stream = to_raw_response_wrapper(
            repositories.ask_stream,
        )

    @cached_property
    def documents(self) -> DocumentsResourceWithRawResponse:
        return DocumentsResourceWithRawResponse(self._repositories.documents)

    @cached_property
    def conversations(self) -> ConversationsResourceWithRawResponse:
        return ConversationsResourceWithRawResponse(self._repositories.conversations)


class AsyncRepositoriesResourceWithRawResponse:
    def __init__(self, repositories: AsyncRepositoriesResource) -> None:
        self._repositories = repositories

        self.create = async_to_raw_response_wrapper(
            repositories.create,
        )
        self.list = async_to_raw_response_wrapper(
            repositories.list,
        )
        self.retrieve = async_to_raw_response_wrapper(
            repositories.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            repositories.update,
        )
        self.delete = async_to_raw_response_wrapper(
            repositories.delete,
        )
        self.ask = async_to_raw_response_wrapper(
            repositories.ask,
        )
        self.ask_stream = async_to_raw_response_wrapper(
            repositories.ask_stream,
        )

    @cached_property
    def documents(self) -> AsyncDocumentsResourceWithRawResponse:
        return AsyncDocumentsResourceWithRawResponse(self._repositories.documents)

    @cached_property
    def conversations(self) -> AsyncConversationsResourceWithRawResponse:
        return AsyncConversationsResourceWithRawResponse(self._repositories.conversations)


class RepositoriesResourceWithStreamingResponse:
    def __init__(self, repositories: RepositoriesResource) -> None:
        self._repositories = repositories

        self.create = to_streamed_response_wrapper(
            repositories.create,
        )
        self.list = to_streamed_response_wrapper(
            repositories.list,
        )
        self.retrieve = to_streamed_response_wrapper(
            repositories.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            repositories.update,
        )
        self.delete = to_streamed_response_wrapper(
            repositories.delete,
        )
        self.ask = to_streamed_response_wrapper(
            repositories.ask,
        )
        self.ask_stream = to_streamed_response_wrapper(
            repositories.ask_stream,
        )

    @cached_property
    def documents(self) -> DocumentsResourceWithStreamingResponse:
        return DocumentsResourceWithStreamingResponse(self._repositories.documents)

    @cached_property
    def conversations(self) -> ConversationsResourceWithStreamingResponse:
        return ConversationsResourceWithStreamingResponse(self._repositories.conversations)


class AsyncRepositoriesResourceWithStreamingResponse:
    def __init__(self, repositories: AsyncRepositoriesResource) -> None:
        self._repositories = repositories

        self.create = async_to_streamed_response_wrapper(
            repositories.create,
        )
        self.list = async_to_streamed_response_wrapper(
            repositories.list,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            repositories.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            repositories.update,
        )
        self.delete = async_to_streamed_response_wrapper(
            repositories.delete,
        )
        self.ask = async_to_streamed_response_wrapper(
            repositories.ask,
        )
        self.ask_stream = async_to_streamed_response_wrapper(
            repositories.ask_stream,
        )

    @cached_property
    def documents(self) -> AsyncDocumentsResourceWithStreamingResponse:
        return AsyncDocumentsResourceWithStreamingResponse(self._repositories.documents)

    @cached_property
    def conversations(self) -> AsyncConversationsResourceWithStreamingResponse:
        return AsyncConversationsResourceWithStreamingResponse(self._repositories.conversations)
