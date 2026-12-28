# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

import httpx

from typing import Mapping, cast
from ..._types import FileTypes, SequenceNotStr

from ..._types import Body, Omit, Query, Headers, NotGiven, NoneType, omit, not_given
from ..._files import deepcopy_with_paths
from ..._utils import extract_files, path_template, maybe_transform, async_maybe_transform, strip_not_given
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    BinaryAPIResponse,
    AsyncBinaryAPIResponse,
    StreamedBinaryAPIResponse,
    AsyncStreamedBinaryAPIResponse,
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
    to_custom_raw_response_wrapper,
    to_custom_streamed_response_wrapper,
    async_to_custom_raw_response_wrapper,
    async_to_custom_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.repositories.repository_document_list import RepositoryDocumentList
from ...types.repositories import document_add_params

__all__ = ["DocumentsResource", "AsyncDocumentsResource"]


class DocumentsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> DocumentsResourceWithRawResponse:
        return DocumentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DocumentsResourceWithStreamingResponse:
        return DocumentsResourceWithStreamingResponse(self)

    def add(
        self,
        repository_id: str,
        *,
        files: SequenceNotStr[FileTypes],
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> RepositoryDocumentList:
        """
        Add files to a repository; they are processed in the background. The request is checked whole: one file of the wrong type or size, or with a name the repository already holds, refuses all of it and is named. The response lists the documents you added, not the ones already there. Poll `GET /repositories/{id}/documents` until none is `PROCESSING`.

        A repository holds up to 500 documents, each under its own name.

        Needs the `documents:write` scope.

        Args:
            repository_id: The repository's `id`, `rep_…`
            files: PDF files to add, one part per file under this name. They can have many pages. Up to 100 files, 15 MB each, 90 MB per request.
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            RepositoryDocumentList: The documents you added. One that could not be taken in is `FAILED`.

        Example:
            ```python
            repository_documents = client.repositories.documents.add(
                repository_id="repositoryId",
                files=[b"file"],
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        body = deepcopy_with_paths(
            {
                "files": files,
            },
            [["files", "<array>"]],
        )
        extracted_files = extract_files(cast(Mapping[str, object], body), paths=[["files", "<array>"]], array_format="repeat")
        extra_headers = {"Content-Type": "multipart/form-data", **(extra_headers or {})}
        return self._post(
            path_template("/repositories/{repository_id}/documents", **{"repository_id": repository_id}),
            body=maybe_transform(body, document_add_params.DocumentAddParams),
            files=extracted_files,
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=RepositoryDocumentList,
        )

    def list(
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
    ) -> RepositoryDocumentList:
        """
        Every document of the repository with its state, in the order they were added. Poll it after adding some: a `PROCESSED` document can be asked about, a `FAILED` one says why in `failureMessage`. The list comes whole, without pages.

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
            RepositoryDocumentList: The documents.

        Example:
            ```python
            repository_documents = client.repositories.documents.list(
                repository_id="repositoryId",
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        return self._get(
            path_template("/repositories/{repository_id}/documents", **{"repository_id": repository_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=RepositoryDocumentList,
        )

    def delete(
        self,
        document_id: str,
        *,
        repository_id: str,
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
        Delete a document, its original and everything read from it, for good. Answers already kept in a conversation stay; their sources from it are marked `documentRemoved`. After a `502`, send the request again.

        Needs the `documents:delete` scope.

        Args:
            document_id: The document's `id`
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
            client.repositories.documents.delete(
                repository_id="repositoryId",
                document_id="documentId",
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        if document_id is None or (isinstance(document_id, str) and not document_id):
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template(
                "/repositories/{repository_id}/documents/{document_id}",
                **{"repository_id": repository_id, "document_id": document_id},
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )

    def download(
        self,
        document_id: str,
        *,
        repository_id: str,
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> BinaryAPIResponse:
        """
        The original file, byte for byte as you added it. Use it to show a source: open the PDF at the page the source names.

        Needs the `documents:read` scope.

        Args:
            document_id: The document's `id`
            repository_id: The repository's `id`, `rep_…`
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            BinaryAPIResponse: The file.

        Example:
            ```python
            document = client.repositories.documents.download(
                repository_id="repositoryId",
                document_id="documentId",
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        if document_id is None or (isinstance(document_id, str) and not document_id):
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        extra_headers = {"Accept": "application/pdf", **(extra_headers or {})}
        return self._get(
            path_template(
                "/repositories/{repository_id}/documents/{document_id}/file",
                **{"repository_id": repository_id, "document_id": document_id},
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=BinaryAPIResponse,
        )


class AsyncDocumentsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncDocumentsResourceWithRawResponse:
        return AsyncDocumentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDocumentsResourceWithStreamingResponse:
        return AsyncDocumentsResourceWithStreamingResponse(self)

    async def add(
        self,
        repository_id: str,
        *,
        files: SequenceNotStr[FileTypes],
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> RepositoryDocumentList:
        """
        Add files to a repository; they are processed in the background. The request is checked whole: one file of the wrong type or size, or with a name the repository already holds, refuses all of it and is named. The response lists the documents you added, not the ones already there. Poll `GET /repositories/{id}/documents` until none is `PROCESSING`.

        A repository holds up to 500 documents, each under its own name.

        Needs the `documents:write` scope.

        Args:
            repository_id: The repository's `id`, `rep_…`
            files: PDF files to add, one part per file under this name. They can have many pages. Up to 100 files, 15 MB each, 90 MB per request.
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            RepositoryDocumentList: The documents you added. One that could not be taken in is `FAILED`.

        Example:
            ```python
            repository_documents = await client.repositories.documents.add(
                repository_id="repositoryId",
                files=[b"file"],
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        body = deepcopy_with_paths(
            {
                "files": files,
            },
            [["files", "<array>"]],
        )
        extracted_files = extract_files(cast(Mapping[str, object], body), paths=[["files", "<array>"]], array_format="repeat")
        extra_headers = {"Content-Type": "multipart/form-data", **(extra_headers or {})}
        return await self._post(
            path_template("/repositories/{repository_id}/documents", **{"repository_id": repository_id}),
            body=await async_maybe_transform(body, document_add_params.DocumentAddParams),
            files=extracted_files,
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=RepositoryDocumentList,
        )

    async def list(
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
    ) -> RepositoryDocumentList:
        """
        Every document of the repository with its state, in the order they were added. Poll it after adding some: a `PROCESSED` document can be asked about, a `FAILED` one says why in `failureMessage`. The list comes whole, without pages.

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
            RepositoryDocumentList: The documents.

        Example:
            ```python
            repository_documents = await client.repositories.documents.list(
                repository_id="repositoryId",
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        return await self._get(
            path_template("/repositories/{repository_id}/documents", **{"repository_id": repository_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=RepositoryDocumentList,
        )

    async def delete(
        self,
        document_id: str,
        *,
        repository_id: str,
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
        Delete a document, its original and everything read from it, for good. Answers already kept in a conversation stay; their sources from it are marked `documentRemoved`. After a `502`, send the request again.

        Needs the `documents:delete` scope.

        Args:
            document_id: The document's `id`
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
            await client.repositories.documents.delete(
                repository_id="repositoryId",
                document_id="documentId",
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        if document_id is None or (isinstance(document_id, str) and not document_id):
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template(
                "/repositories/{repository_id}/documents/{document_id}",
                **{"repository_id": repository_id, "document_id": document_id},
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )

    async def download(
        self,
        document_id: str,
        *,
        repository_id: str,
        x_api_version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AsyncBinaryAPIResponse:
        """
        The original file, byte for byte as you added it. Use it to show a source: open the PDF at the page the source names.

        Needs the `documents:read` scope.

        Args:
            document_id: The document's `id`
            repository_id: The repository's `id`, `rep_…`
            x_api_version: Contract version. Currently only `2026-09-05`. Omit to get the current version. An unsupported value is rejected with 400.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AsyncBinaryAPIResponse: The file.

        Example:
            ```python
            document = await client.repositories.documents.download(
                repository_id="repositoryId",
                document_id="documentId",
            )
            ```
        """
        if repository_id is None or (isinstance(repository_id, str) and not repository_id):
            raise ValueError(f"Expected a non-empty value for `repository_id` but received {repository_id!r}")
        if document_id is None or (isinstance(document_id, str) and not document_id):
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        extra_headers = {**strip_not_given({"X-Api-Version": x_api_version}), **(extra_headers or {})}
        extra_headers = {"Accept": "application/pdf", **(extra_headers or {})}
        return await self._get(
            path_template(
                "/repositories/{repository_id}/documents/{document_id}/file",
                **{"repository_id": repository_id, "document_id": document_id},
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AsyncBinaryAPIResponse,
        )


class DocumentsResourceWithRawResponse:
    def __init__(self, documents: DocumentsResource) -> None:
        self._documents = documents

        self.add = to_raw_response_wrapper(
            documents.add,
        )
        self.list = to_raw_response_wrapper(
            documents.list,
        )
        self.delete = to_raw_response_wrapper(
            documents.delete,
        )
        self.download = to_custom_raw_response_wrapper(
            documents.download,
            BinaryAPIResponse,
        )


class AsyncDocumentsResourceWithRawResponse:
    def __init__(self, documents: AsyncDocumentsResource) -> None:
        self._documents = documents

        self.add = async_to_raw_response_wrapper(
            documents.add,
        )
        self.list = async_to_raw_response_wrapper(
            documents.list,
        )
        self.delete = async_to_raw_response_wrapper(
            documents.delete,
        )
        self.download = async_to_custom_raw_response_wrapper(
            documents.download,
            AsyncBinaryAPIResponse,
        )


class DocumentsResourceWithStreamingResponse:
    def __init__(self, documents: DocumentsResource) -> None:
        self._documents = documents

        self.add = to_streamed_response_wrapper(
            documents.add,
        )
        self.list = to_streamed_response_wrapper(
            documents.list,
        )
        self.delete = to_streamed_response_wrapper(
            documents.delete,
        )
        self.download = to_custom_streamed_response_wrapper(
            documents.download,
            StreamedBinaryAPIResponse,
        )


class AsyncDocumentsResourceWithStreamingResponse:
    def __init__(self, documents: AsyncDocumentsResource) -> None:
        self._documents = documents

        self.add = async_to_streamed_response_wrapper(
            documents.add,
        )
        self.list = async_to_streamed_response_wrapper(
            documents.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            documents.delete,
        )
        self.download = async_to_custom_streamed_response_wrapper(
            documents.download,
            AsyncStreamedBinaryAPIResponse,
        )
