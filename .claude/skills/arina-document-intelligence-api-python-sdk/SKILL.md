---
name: arina-grid-di-api-python-sdk
description: "Python SDK for Arina Document Intelligence API. Use when writing Python code that calls Arina Document Intelligence API with the arina-grid-di package: installing it, constructing and authenticating the client, and calling API operations."
---

# Arina Document Intelligence API Python SDK

Generated Python client for Arina Document Intelligence API, published as `arina-grid-di`. Use the generated client instead of hand-writing HTTP requests.

## Install

```sh
pip install arina-grid-di
```

## Client setup and authentication

```python
import os

from arina_grid_di import ArinaDocumentIntelligenceAPI

client = ArinaDocumentIntelligenceAPI(
    api_key=os.environ.get("ARINA_GRID_API_KEY"),
)
```

Provide credentials using the options below. Environment variables are read automatically when the target runtime supports them:

- `api_key` (env: `ARINA_GRID_API_KEY`) — Credential for the ApiKey scheme.

## Calling operations

```python
import os

from arina_grid_di import ArinaDocumentIntelligenceAPI

client = ArinaDocumentIntelligenceAPI(
    api_key=os.environ.get("ARINA_GRID_API_KEY"),
)

extraction = client.extraction.create_extract_run(
    file=b"file",
    config='{"config": {"jsonSchema": {"type": "object", "properties": {"invoiceNumber": {"type": ["string", "null"]}, "invoiceTotal": {"type": ["number", "null"], "description": "Total amount due"}}}, "citationsEnabled": true}}',
)

print(extraction)
```

Method names, parameter shapes, and response types are generated from the API description — do not guess them. Look up the exact call signature in [api.md](../../../api.md) before writing a call.

## Streaming

Streaming endpoints return an iterator that yields results as the server emits them.

```python
stream = client.repositories.ask_stream(
    repository_id="repositoryId",
    question="What notice period applies to termination?",
)

for answer_event in stream:
    print(answer_event)
```

## Error handling

Non-success responses throw generated API errors. Error objects expose status, headers, response body, and request metadata where the target runtime supports it.

```python
from arina_grid_di import APIStatusError

try:
    extraction = client.extraction.create_extract_run(
        file=b"file",
        config='{"config": {"jsonSchema": {"type": "object", "properties": {"invoiceNumber": {"type": ["string", "null"]}, "invoiceTotal": {"type": ["number", "null"], "description": "Total amount due"}}}, "citationsEnabled": true}}',
    )
except APIStatusError as err:
    print(err.status_code, err.message)
    raise
```

## Requirements

- Python 3.11 or newer

## Reference files

- [README.md](../../../README.md) — full feature tour: client options, retries and timeouts, file uploads, raw responses, undocumented requests, logging.
- [api.md](../../../api.md) — complete catalogue of every operation with request and response types.
