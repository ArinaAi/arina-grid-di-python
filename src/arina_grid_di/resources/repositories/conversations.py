# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, NoneType, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform, strip_not_given
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.repositories.conversation_list import ConversationList
from ...types.repositories import conversation_list_params, conversation_retrieve_params, conversation_delete_params
from ...types.repositories.conversation_turns import ConversationTurns

__all__ = ["ConversationsResource", "AsyncConversationsResource"]


class ConversationsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ConversationsResourceWithRawResponse:
        return ConversationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ConversationsResourceWithStreamingResponse:
        return ConversationsResourceWithStreamingResponse(self)

    def list(
        self,
        repository_id: str,
        *,
        limit: int | Omit = omit,
        before: str | Omit = omit,
        end_user_id: str | Omit = omit,
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ConversationList:
        """
        Your conversations in a repository, the most recently used first. They belong to the API key that asked: another key does not see them.

        Needs the `ask` scope.

        Args:
            repository_id: The repository's `id`, `rep_…`
            limit: How many to return
            before: For the next page: the `nextBefore` of the one you have, as it came
            end_user_id: Your own id for one of your users, as sent with the questions: lists that person's conversations. Without it, the ones asked without it.
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            ConversationList: The conversations.

        Example:
            ```python
            conversations = client.repositories.conversations.list(
                repository_id="repositoryId",
                limit=20,
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        return self._get(
            path_template("/repositories/{repository_id}/conversations", **{"repository_id": repository_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=maybe_transform(
                    {"limit": limit, "before": before, "end_user_id": end_user_id},
                    conversation_list_params.ConversationListParams,
                ),
            ),
            cast_to=ConversationList,
        )

    def retrieve(
        self,
        conversation_id: str,
        *,
        repository_id: str,
        limit: int | Omit = omit,
        before: str | Omit = omit,
        end_user_id: str | Omit = omit,
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ConversationTurns:
        """
        The questions and answers of a conversation, each answer with its sources. The first page holds the latest ones, and `nextBefore` leads to the page before it; within a page the oldest comes first. An answer from the agent is kept as its text, without `output`.

        Needs the `ask` scope.

        Args:
            conversation_id: The conversation's `id`, a UUID
            repository_id: The repository's `id`, `rep_…`
            limit: How many to return
            before: For the next page: the `nextBefore` of the one you have, as it came
            end_user_id: The `endUserId` it was started with, if any
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            ConversationTurns: The conversation.

        Example:
            ```python
            conversation = client.repositories.conversations.retrieve(
                repository_id="repositoryId",
                conversation_id="conversationId",
                limit=50,
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        if conversation_id is None or (isinstance(conversation_id, str) and not conversation_id):
            raise ValueError(f"Expected a non-empty value for `conversation_id` but received {conversation_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        return self._get(
            path_template(
                "/repositories/{repository_id}/conversations/{conversation_id}",
                **{"repository_id": repository_id, "conversation_id": conversation_id},
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=maybe_transform(
                    {"limit": limit, "before": before, "end_user_id": end_user_id},
                    conversation_retrieve_params.ConversationRetrieveParams,
                ),
            ),
            cast_to=ConversationTurns,
        )

    def delete(
        self,
        conversation_id: str,
        *,
        repository_id: str,
        end_user_id: str | Omit = omit,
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
        Delete a conversation with its questions and answers, for good. The documents stay.

        Needs the `ask` scope.

        Args:
            conversation_id: The conversation's `id`, a UUID
            repository_id: The repository's `id`, `rep_…`
            end_user_id: The `endUserId` it was started with, if any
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
            client.repositories.conversations.delete(
                repository_id="repositoryId",
                conversation_id="conversationId",
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        if conversation_id is None or (isinstance(conversation_id, str) and not conversation_id):
            raise ValueError(f"Expected a non-empty value for `conversation_id` but received {conversation_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template(
                "/repositories/{repository_id}/conversations/{conversation_id}",
                **{"repository_id": repository_id, "conversation_id": conversation_id},
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=maybe_transform(
                    {"end_user_id": end_user_id}, conversation_delete_params.ConversationDeleteParams
                ),
            ),
            cast_to=NoneType,
        )


class AsyncConversationsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncConversationsResourceWithRawResponse:
        return AsyncConversationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncConversationsResourceWithStreamingResponse:
        return AsyncConversationsResourceWithStreamingResponse(self)

    async def list(
        self,
        repository_id: str,
        *,
        limit: int | Omit = omit,
        before: str | Omit = omit,
        end_user_id: str | Omit = omit,
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ConversationList:
        """
        Your conversations in a repository, the most recently used first. They belong to the API key that asked: another key does not see them.

        Needs the `ask` scope.

        Args:
            repository_id: The repository's `id`, `rep_…`
            limit: How many to return
            before: For the next page: the `nextBefore` of the one you have, as it came
            end_user_id: Your own id for one of your users, as sent with the questions: lists that person's conversations. Without it, the ones asked without it.
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            ConversationList: The conversations.

        Example:
            ```python
            conversations = await client.repositories.conversations.list(
                repository_id="repositoryId",
                limit=20,
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        return await self._get(
            path_template("/repositories/{repository_id}/conversations", **{"repository_id": repository_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=await async_maybe_transform(
                    {"limit": limit, "before": before, "end_user_id": end_user_id},
                    conversation_list_params.ConversationListParams,
                ),
            ),
            cast_to=ConversationList,
        )

    async def retrieve(
        self,
        conversation_id: str,
        *,
        repository_id: str,
        limit: int | Omit = omit,
        before: str | Omit = omit,
        end_user_id: str | Omit = omit,
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ConversationTurns:
        """
        The questions and answers of a conversation, each answer with its sources. The first page holds the latest ones, and `nextBefore` leads to the page before it; within a page the oldest comes first. An answer from the agent is kept as its text, without `output`.

        Needs the `ask` scope.

        Args:
            conversation_id: The conversation's `id`, a UUID
            repository_id: The repository's `id`, `rep_…`
            limit: How many to return
            before: For the next page: the `nextBefore` of the one you have, as it came
            end_user_id: The `endUserId` it was started with, if any
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            ConversationTurns: The conversation.

        Example:
            ```python
            conversation = await client.repositories.conversations.retrieve(
                repository_id="repositoryId",
                conversation_id="conversationId",
                limit=50,
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        if conversation_id is None or (isinstance(conversation_id, str) and not conversation_id):
            raise ValueError(f"Expected a non-empty value for `conversation_id` but received {conversation_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        return await self._get(
            path_template(
                "/repositories/{repository_id}/conversations/{conversation_id}",
                **{"repository_id": repository_id, "conversation_id": conversation_id},
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=await async_maybe_transform(
                    {"limit": limit, "before": before, "end_user_id": end_user_id},
                    conversation_retrieve_params.ConversationRetrieveParams,
                ),
            ),
            cast_to=ConversationTurns,
        )

    async def delete(
        self,
        conversation_id: str,
        *,
        repository_id: str,
        end_user_id: str | Omit = omit,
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
        Delete a conversation with its questions and answers, for good. The documents stay.

        Needs the `ask` scope.

        Args:
            conversation_id: The conversation's `id`, a UUID
            repository_id: The repository's `id`, `rep_…`
            end_user_id: The `endUserId` it was started with, if any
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
            await client.repositories.conversations.delete(
                repository_id="repositoryId",
                conversation_id="conversationId",
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        if conversation_id is None or (isinstance(conversation_id, str) and not conversation_id):
            raise ValueError(f"Expected a non-empty value for `conversation_id` but received {conversation_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template(
                "/repositories/{repository_id}/conversations/{conversation_id}",
                **{"repository_id": repository_id, "conversation_id": conversation_id},
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=await async_maybe_transform(
                    {"end_user_id": end_user_id}, conversation_delete_params.ConversationDeleteParams
                ),
            ),
            cast_to=NoneType,
        )


class ConversationsResourceWithRawResponse:
    def __init__(self, conversations: ConversationsResource) -> None:
        self._conversations = conversations

        self.list = to_raw_response_wrapper(
            conversations.list,
        )
        self.retrieve = to_raw_response_wrapper(
            conversations.retrieve,
        )
        self.delete = to_raw_response_wrapper(
            conversations.delete,
        )


class AsyncConversationsResourceWithRawResponse:
    def __init__(self, conversations: AsyncConversationsResource) -> None:
        self._conversations = conversations

        self.list = async_to_raw_response_wrapper(
            conversations.list,
        )
        self.retrieve = async_to_raw_response_wrapper(
            conversations.retrieve,
        )
        self.delete = async_to_raw_response_wrapper(
            conversations.delete,
        )


class ConversationsResourceWithStreamingResponse:
    def __init__(self, conversations: ConversationsResource) -> None:
        self._conversations = conversations

        self.list = to_streamed_response_wrapper(
            conversations.list,
        )
        self.retrieve = to_streamed_response_wrapper(
            conversations.retrieve,
        )
        self.delete = to_streamed_response_wrapper(
            conversations.delete,
        )


class AsyncConversationsResourceWithStreamingResponse:
    def __init__(self, conversations: AsyncConversationsResource) -> None:
        self._conversations = conversations

        self.list = async_to_streamed_response_wrapper(
            conversations.list,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            conversations.retrieve,
        )
        self.delete = async_to_streamed_response_wrapper(
            conversations.delete,
        )
