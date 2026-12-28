# Arina Document Intelligence Python API

Complete reference of every operation, grouped by resource. See [the README](./README.md) for usage and configuration.

## Contents

- [`Extraction`](#extraction)
  - [Start an extraction run](#start-an-extraction-run)
  - [Get an extraction run](#get-an-extraction-run)
  - [Get the extraction page image](#get-the-extraction-page-image)
  - [Start a batch of extraction runs](#start-a-batch-of-extraction-runs)
  - [Get an extraction batch](#get-an-extraction-batch)
- [`Parse`](#parse)
  - [Start a parse run](#start-a-parse-run)
  - [Get a parse run](#get-a-parse-run)
  - [Get the parse page image](#get-the-parse-page-image)
  - [Start a batch of parse runs](#start-a-batch-of-parse-runs)
  - [Get a parse batch](#get-a-parse-batch)
- [`Account`](#account)
  - [Who am I](#who-am-i)
- [`Extractors`](#extractors)
  - [Create an extractor](#create-an-extractor)
  - [List extractors](#list-extractors)
  - [Get an extractor](#get-an-extractor)
  - [Update an extractor](#update-an-extractor)
  - [Archive or delete an extractor](#archive-or-delete-an-extractor)
  - [`Extractors Versions`](#extractors-versions)
    - [List extractor versions](#list-extractor-versions)
    - [Get an extractor version](#get-an-extractor-version)
- [`Repositories`](#repositories)
  - [Create a repository](#create-a-repository)
  - [List repositories](#list-repositories)
  - [Get a repository](#get-a-repository)
  - [Update a repository](#update-a-repository)
  - [Delete a repository](#delete-a-repository)
  - [Ask a question](#ask-a-question)
  - [Ask a question, as events](#ask-a-question-as-events)
  - [`Repositories Documents`](#repositories-documents)
    - [Add documents](#add-documents)
    - [List documents](#list-documents)
    - [Delete a document](#delete-a-document)
    - [Download a document](#download-a-document)
  - [`Repositories Conversations`](#repositories-conversations)
    - [List conversations](#list-conversations)
    - [Get a conversation](#get-a-conversation)
    - [Delete a conversation](#delete-a-conversation)

## Setup

```python
import os

from arina_grid_di import ArinaDocumentIntelligenceAPI

client = ArinaDocumentIntelligenceAPI(
    api_key=os.environ.get("ARINA_GRID_API_KEY"),
)
```

## `Extraction`

Submit a document and the fields you want — as a JSON Schema inline, or by the id of a saved extractor — and get each value back with a **spatial citation**: the polygon on the page it was read from, the source text, and a recognition score.

Asynchronous: `POST` returns `202` and a run id; poll `GET /extract_runs/{id}` until `PROCESSED`; then `GET .../page` for the image to draw citations on. A field is *located* (citations present), *found but not located* (`citations: []` — printed more than once, or handwritten), or *not on the page* (`null`). Booleans are read from printed Yes/No or a ticked box and are cited only when the answer is printed on the field's own row.

### Start an extraction run

Accept a document and return a run to poll. `config.config` is either an inline `jsonSchema`/`extractionRules`, or an `extractorId` (optionally with `extractorVersion`) naming a saved extractor. `202`: accepted, not complete — poll `GET /extract_runs/{id}`.

| Direction | Type |
| --- | --- |
| Request | [`ExtractionCreateExtractRunParams`](./src/arina_grid_di/types/extraction_create_extract_run_params.py) |
| Response | [`ExtractRun`](./src/arina_grid_di/types/extract_run.py) |

```python
extraction = client.extraction.create_extract_run(
    file=b"file",
    config='{"config": {"jsonSchema": {"type": "object", "properties": {"invoiceNumber": {"type": ["string", "null"]}, "invoiceTotal": {"type": ["number", "null"], "description": "Total amount due"}}}, "citationsEnabled": true}}',
)
```

### Get an extraction run

Report a run's status, and its output with citations once finished.

| Direction | Type |
| --- | --- |
| Response | [`ExtractRun`](./src/arina_grid_di/types/extract_run.py) |

```python
extraction = client.extraction.retrieve_extract_run(
    run_id="runId",
)
```

### Get the extraction page image

Serve the page image a run's citation polygons were measured against.

```python
extraction = client.extraction.list_extract_run_page(
    run_id="runId",
)
```

### Start a batch of extraction runs

Accept up to 100 documents under one `config` and return a batch to poll. Each document becomes an ordinary extraction run, listed in `items` with its run id; results are read from the runs. The request is checked whole: one file of the wrong type or size refuses all of it, naming the files. Available where queued execution is enabled.

| Direction | Type |
| --- | --- |
| Request | [`ExtractionCreateExtractBatchParams`](./src/arina_grid_di/types/extraction_create_extract_batch_params.py) |
| Response | [`RunBatch`](./src/arina_grid_di/types/run_batch.py) |

```python
extraction = client.extraction.create_extract_batch(
    files=[b"file"],
    config='{"config": {"jsonSchema": {"type": "object", "properties": {"invoiceNumber": {"type": ["string", "null"]}, "invoiceTotal": {"type": ["number", "null"], "description": "Total amount due"}}}, "citationsEnabled": true}}',
)
```

### Get an extraction batch

Report a batch's progress: `status`, `counts`, and each document's run and state. Poll this instead of every run; when `status` is `COMPLETED`, read the results from `GET /extract_runs/{id}` for the items you want.

| Direction | Type |
| --- | --- |
| Response | [`RunBatch`](./src/arina_grid_di/types/run_batch.py) |

```python
extraction = client.extraction.retrieve_extract_batch(
    batch_id="batchId",
)
```

## `Parse`

Read page 1 into its structure with **no schema**: every layout block in reading order (type, text, polygon, detection score), each table as HTML (merged cells preserved), and the whole page as markdown. Optionally every text line with its polygon (`includeTextLines`).

Same run lifecycle as extraction. Running headers, footers and page numbers stay in the markdown as HTML comments (`<!-- PageHeader="…" -->`) so nothing is lost but rendered text reads cleanly. Block `type` is an open string (`title`, `sectionHeading`, `text`, `table`, `figure`, `figureCaption`, `formula`, `footnote`, `header`, `footer`, `pageNumber`); treat unknown values as `text`. Block polygons are axis-aligned; text-line polygons may be skewed — draw them as polygons.

### Start a parse run

Read page 1 into layout blocks, tables (HTML) and markdown — no schema. `202`: poll `GET /parse_runs/{id}`.

| Direction | Type |
| --- | --- |
| Request | [`ParseCreateRunParams`](./src/arina_grid_di/types/parse_create_run_params.py) |
| Response | [`ParseRun`](./src/arina_grid_di/types/parse_run.py) |

```python
parse = client.parse.create_run(
    file=b"file",
    config='{"config": {"includeTextLines": false}}',
)
```

### Get a parse run

Report a run's status, and its parsed output once finished.

| Direction | Type |
| --- | --- |
| Response | [`ParseRun`](./src/arina_grid_di/types/parse_run.py) |

```python
parse = client.parse.retrieve_run(
    run_id="runId",
)
```

### Get the parse page image

Serve the page image the output polygons were measured against.

```python
parse = client.parse.list_run_page(
    run_id="runId",
)
```

### Start a batch of parse runs

Accept up to 100 documents under one `config` and return a batch to poll. Each document becomes an ordinary parse run, listed in `items` with its run id; results are read from the runs. The request is checked whole: one file of the wrong type or size refuses all of it, naming the files. Available where queued execution is enabled.

| Direction | Type |
| --- | --- |
| Request | [`ParseCreateBatchParams`](./src/arina_grid_di/types/parse_create_batch_params.py) |
| Response | [`RunBatch`](./src/arina_grid_di/types/run_batch.py) |

```python
parse = client.parse.create_batch(
    files=[b"file"],
    config='{"config": {"includeTextLines": false}}',
)
```

### Get a parse batch

Report a batch's progress: `status`, `counts`, and each document's run and state. Poll this instead of every run; when `status` is `COMPLETED`, read the results from `GET /parse_runs/{id}` for the items you want.

| Direction | Type |
| --- | --- |
| Response | [`RunBatch`](./src/arina_grid_di/types/run_batch.py) |

```python
parse = client.parse.retrieve_batch(
    batch_id="batchId",
)
```

## `Account`

Who you are. Send `X-API-Key`; the key alone decides which organisation's data is read or written and which route groups (`scopes`) are allowed. Keys are issued and managed in the portal, not through this API.

### Who am I

Resolve the presented API key to its organisation and scopes. Derived entirely from the key; the caller declares nothing.

| Direction | Type |
| --- | --- |
| Response | [`Identity`](./src/arina_grid_di/types/identity.py) |

```python
account = client.account.who_am_i()
```

## `Extractors`

A saved, **versioned** extraction configuration for a tenant: the schema, rules and citation settings a run would otherwise carry inline. Save it once, then start runs with `config.extractorId`.

Editing replaces `config` whole and bumps `version`; renaming does not. Pass the `version` you loaded to get `409` on a stale edit. A run records the extractor id and the exact version it used and keeps its own copy of the config, so later edits never change an existing run. `DELETE` archives by default — the record and every version stay, new runs are refused unless a version is pinned; `?permanent=true` removes the record and all versions (runs already made are unaffected). Extractors do not expire.

### Create an extractor

Save a named, versioned extraction configuration. The schema is validated here, so a mistake is a 422 at save time.

| Direction | Type |
| --- | --- |
| Request | [`ExtractorCreateParams`](./src/arina_grid_di/types/extractor_create_params.py) |
| Response | [`Extractor`](./src/arina_grid_di/types/extractor.py) |

```python
extractor = client.extractors.create(
    name="Invoice — EU vendors",
    description=None,
    config={
        "jsonSchema": {"type": "object", "properties": {"invoiceTotal": {"type": ["number", "null"]}}},
        "citationsEnabled": True,
    },
    metadata=None,
)
```

### List extractors

A tenant's extractors, `ACTIVE` by default. `status=ARCHIVED|all` to widen.

| Direction | Type |
| --- | --- |
| Request | [`ExtractorListParams`](./src/arina_grid_di/types/extractor_list_params.py) |
| Response | [`ExtractorList`](./src/arina_grid_di/types/extractor_list.py) |

```python
extractors = client.extractors.list()
```

### Get an extractor

The current version of one extractor.

| Direction | Type |
| --- | --- |
| Response | [`Extractor`](./src/arina_grid_di/types/extractor.py) |

```python
extractor = client.extractors.retrieve(
    extractor_id="extractorId",
)
```

### Update an extractor

Rename, describe or reconfigure. Only a `config` change bumps the version. Send `version` to get a 409 on a stale edit.

| Direction | Type |
| --- | --- |
| Request | [`ExtractorUpdateParams`](./src/arina_grid_di/types/extractor_update_params.py) |
| Response | [`Extractor`](./src/arina_grid_di/types/extractor.py) |

```python
extractor = client.extractors.update(
    extractor_id="extractorId",
    name=None,
    description=None,
    config=None,
    metadata=None,
    version=None,
)
```

### Archive or delete an extractor

Archive by default (record and versions kept, new runs refused). `permanent=true` removes the record and every version; runs already made keep their frozen config.

| Direction | Type |
| --- | --- |
| Request | [`ExtractorDeleteParams`](./src/arina_grid_di/types/extractor_delete_params.py) |
| Response | [`ExtractorDeleteResponse`](./src/arina_grid_di/types/extractor_delete_response.py) |

```python
extractor = client.extractors.delete(
    extractor_id="extractorId",
    permanent=False,
)
```

### `Extractors Versions`

A saved, **versioned** extraction configuration for a tenant: the schema, rules and citation settings a run would otherwise carry inline. Save it once, then start runs with `config.extractorId`.

Editing replaces `config` whole and bumps `version`; renaming does not. Pass the `version` you loaded to get `409` on a stale edit. A run records the extractor id and the exact version it used and keeps its own copy of the config, so later edits never change an existing run. `DELETE` archives by default — the record and every version stay, new runs are refused unless a version is pinned; `?permanent=true` removes the record and all versions (runs already made are unaffected). Extractors do not expire.

#### List extractor versions

Every immutable config snapshot, newest first.

| Direction | Type |
| --- | --- |
| Response | [`ExtractorVersionList`](./src/arina_grid_di/types/extractors/extractor_version_list.py) |

```python
extractor_versions = client.extractors.versions.list(
    extractor_id="extractorId",
)
```

#### Get an extractor version

One config snapshot by number.

| Direction | Type |
| --- | --- |
| Response | [`ExtractorVersion`](./src/arina_grid_di/types/extractors/extractor_version.py) |

```python
version = client.extractors.versions.retrieve(
    extractor_id="extractorId",
    version=1,
)
```

## `Repositories`

A repository is a named set of documents you keep, add to and ask questions over. Every answer comes with its sources: the passages it was written from, with their document and pages.

Add PDF files, of many pages if need be. Poll the documents until none is `PROCESSING`, then ask. By default the question is searched for and answered from the passages found. With `agent: true` the repository's agent answers it: it searches as often as it needs, opens documents and quotes them. Each answer is kept in a conversation.

**Ask your documents**, in the introduction, shows the whole flow.

### Create a repository

Create an empty repository. Two can have the same name; the `id` tells them apart. An organisation holds up to 100.

Needs the `documents:write` scope.

| Direction | Type |
| --- | --- |
| Request | [`RepositoryCreateParams`](./src/arina_grid_di/types/repository_create_params.py) |
| Response | [`Repository`](./src/arina_grid_di/types/repository.py) |

```python
repository = client.repositories.create(
    name="Supplier contracts",
    description="Signed agreements and their amendments",
)
```

### List repositories

Every repository of your organisation, newest first, each with its document counts. The list comes whole, without pages.

Needs the `documents:read` scope.

| Direction | Type |
| --- | --- |
| Response | [`RepositoryList`](./src/arina_grid_di/types/repository_list.py) |

```python
repositories = client.repositories.list()
```

### Get a repository

One repository. `documentCounts` says how many of its documents are still being processed, so one call can tell you when all of them are ready.

Needs the `documents:read` scope.

| Direction | Type |
| --- | --- |
| Response | [`Repository`](./src/arina_grid_di/types/repository.py) |

```python
repository = client.repositories.retrieve(
    repository_id="repositoryId",
)
```

### Update a repository

Change its name, its description or both. A field you leave out stays as it is; `description: null` removes the description.

Needs the `documents:write` scope.

| Direction | Type |
| --- | --- |
| Request | [`RepositoryUpdateParams`](./src/arina_grid_di/types/repository_update_params.py) |
| Response | [`Repository`](./src/arina_grid_di/types/repository.py) |

```python
repository = client.repositories.update(
    repository_id="repositoryId",
    name="Supplier contracts 2026",
)
```

### Delete a repository

Delete a repository with its documents and its conversations, for good. After a `502` or `503`, send the request again: it deletes what is left.

Needs the `documents:delete` scope.

```python
client.repositories.delete(
    repository_id="repositoryId",
)
```

### Ask a question

Answer a question from the repository's `PROCESSED` documents, or from the ones in `documentIds`, up to 20. The answer is one JSON object.

A JSON answer sends nothing until it is whole. Most take seconds; one from the agent can take minutes, so give your client a timeout of 600 seconds. When the documents do not answer the question, the answer says so.

**Ask your documents**, in the introduction, explains the agent, the events and follow-up questions.

Needs the `ask` scope.

| Direction | Type |
| --- | --- |
| Request | [`RepositoryAskParams`](./src/arina_grid_di/types/repository_ask_params.py) |
| Response | [`Answer`](./src/arina_grid_di/types/answer.py) |

```python
repository = client.repositories.ask(
    repository_id="repositoryId",
    question="What notice period applies to termination?",
)
```

### Ask a question, as events

The same question and answer, sent as it is written: `step` events while the agent works, then `sources`, the text in `delta` pieces, and `done`. An `error` event means the answer broke off.

Needs the `ask` scope.

| Direction | Type |
| --- | --- |
| Request | [`RepositoryAskStreamParams`](./src/arina_grid_di/types/repository_ask_stream_params.py) |
| Response | [`RepositoryAskStreamResponse`](./src/arina_grid_di/types/repository_ask_stream_response.py) |

```python
stream = client.repositories.ask_stream(
    repository_id="repositoryId",
    question="What notice period applies to termination?",
)

for answer_event in stream:
    print(answer_event)
```

### `Repositories Documents`

A repository is a named set of documents you keep, add to and ask questions over. Every answer comes with its sources: the passages it was written from, with their document and pages.

Add PDF files, of many pages if need be. Poll the documents until none is `PROCESSING`, then ask. By default the question is searched for and answered from the passages found. With `agent: true` the repository's agent answers it: it searches as often as it needs, opens documents and quotes them. Each answer is kept in a conversation.

**Ask your documents**, in the introduction, shows the whole flow.

#### Add documents

Add files to a repository; they are processed in the background. The request is checked whole: one file of the wrong type or size, or with a name the repository already holds, refuses all of it and is named. The response lists the documents you added, not the ones already there. Poll `GET /repositories/{id}/documents` until none is `PROCESSING`.

A repository holds up to 500 documents, each under its own name.

Needs the `documents:write` scope.

| Direction | Type |
| --- | --- |
| Request | [`DocumentAddParams`](./src/arina_grid_di/types/repositories/document_add_params.py) |
| Response | [`RepositoryDocumentList`](./src/arina_grid_di/types/repositories/repository_document_list.py) |

```python
repository_documents = client.repositories.documents.add(
    repository_id="repositoryId",
    files=[b"file"],
)
```

#### List documents

Every document of the repository with its state, in the order they were added. Poll it after adding some: a `PROCESSED` document can be asked about, a `FAILED` one says why in `failureMessage`. The list comes whole, without pages.

Needs the `documents:read` scope.

| Direction | Type |
| --- | --- |
| Response | [`RepositoryDocumentList`](./src/arina_grid_di/types/repositories/repository_document_list.py) |

```python
repository_documents = client.repositories.documents.list(
    repository_id="repositoryId",
)
```

#### Delete a document

Delete a document, its original and everything read from it, for good. Answers already kept in a conversation stay; their sources from it are marked `documentRemoved`. After a `502`, send the request again.

Needs the `documents:delete` scope.

```python
client.repositories.documents.delete(
    repository_id="repositoryId",
    document_id="documentId",
)
```

#### Download a document

The original file, byte for byte as you added it. Use it to show a source: open the PDF at the page the source names.

Needs the `documents:read` scope.

```python
document = client.repositories.documents.download(
    repository_id="repositoryId",
    document_id="documentId",
)
```

### `Repositories Conversations`

A repository is a named set of documents you keep, add to and ask questions over. Every answer comes with its sources: the passages it was written from, with their document and pages.

Add PDF files, of many pages if need be. Poll the documents until none is `PROCESSING`, then ask. By default the question is searched for and answered from the passages found. With `agent: true` the repository's agent answers it: it searches as often as it needs, opens documents and quotes them. Each answer is kept in a conversation.

**Ask your documents**, in the introduction, shows the whole flow.

#### List conversations

Your conversations in a repository, the most recently used first. They belong to the API key that asked: another key does not see them.

Needs the `ask` scope.

| Direction | Type |
| --- | --- |
| Request | [`ConversationListParams`](./src/arina_grid_di/types/repositories/conversation_list_params.py) |
| Response | [`ConversationList`](./src/arina_grid_di/types/repositories/conversation_list.py) |

```python
conversations = client.repositories.conversations.list(
    repository_id="repositoryId",
    limit=20,
)
```

#### Get a conversation

The questions and answers of a conversation, each answer with its sources. The first page holds the latest ones, and `nextBefore` leads to the page before it; within a page the oldest comes first. An answer from the agent is kept as its text, without `output`.

Needs the `ask` scope.

| Direction | Type |
| --- | --- |
| Request | [`ConversationRetrieveParams`](./src/arina_grid_di/types/repositories/conversation_retrieve_params.py) |
| Response | [`ConversationTurns`](./src/arina_grid_di/types/repositories/conversation_turns.py) |

```python
conversation = client.repositories.conversations.retrieve(
    repository_id="repositoryId",
    conversation_id="conversationId",
    limit=50,
)
```

#### Delete a conversation

Delete a conversation with its questions and answers, for good. The documents stay.

Needs the `ask` scope.

| Direction | Type |
| --- | --- |
| Request | [`ConversationDeleteParams`](./src/arina_grid_di/types/repositories/conversation_delete_params.py) |

```python
client.repositories.conversations.delete(
    repository_id="repositoryId",
    conversation_id="conversationId",
)
```
