# Scalar

This library provides convenient access to the Scalar REST API from Python.

The full API of this library can be found in [api.md](https://github.com/scalar/scalar-python/blob/main/api.md).

<br />

## Contents

- [Installation](#installation)
- [Usage](#usage)
- [API Reference](https://github.com/scalar/scalar-python/blob/main/api.md)
- [Async](#async)
- [Authentication](#authentication)
- [Errors](#errors)
- [Client Options](#client-options)
- [Retries and Timeouts](#retries-and-timeouts)
- [Raw responses](#raw-responses)
- [Undocumented requests](#undocumented-requests)
- [Logging](#logging)
- [Requirements](#requirements)

<br />

## Installation

```sh
pip install scalar-sdk
```

<br />

## Usage

```python
import os

from scalar_sdk import Scalar

client = Scalar(
    bearer_auth=os.environ.get("BEARER_AUTH"),
)

registry = client.registry.list_all_api_documents()

print(registry)
```

The examples in the following sections assume a `client` configured as shown above.

See the [API reference](https://github.com/scalar/scalar-python/blob/main/api.md) for every available operation.

<br />

## Async

Every client has an `Async` counterpart (`AsyncScalar`) exposing the same resource tree with `await`.

```python
import asyncio

from scalar_sdk import AsyncScalar


async def main() -> None:
    client = AsyncScalar()
    registry = await client.registry.list_all_api_documents()


asyncio.run(main())
```

The async client sends requests through httpx by default. To use aiohttp instead, install the `aiohttp` extra (`pip install 'scalar-sdk[aiohttp]'`, quoted because shells such as zsh expand the brackets) and pass `http_client=DefaultAioHttpClient()` (`from scalar_sdk import DefaultAioHttpClient`) to `AsyncScalar`.

<br />

## Authentication

Pass credentials to the generated client constructor. Environment variables are read automatically when supported by the target runtime.

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `bearer_auth` | `str \| AuthTokenProvider \| None` | - | Credential for the BearerAuth scheme. Defaults to BEARER_AUTH. |
| `o_auth2` | `str \| AuthTokenProvider \| None` | - | Authorization code with PKCE (S256), for apps acting on behalf of a Scalar user. Each scope implies the weaker ones. Defaults to SCALAR_OAUTH_TOKEN. |

Declared schemes:

- `BearerAuth` bearer token
- `OAuth2` OAuth2/OpenID Connect

<br />

## Errors

Non-success responses throw generated API errors. Error objects expose status, headers, response body, and request metadata where the target runtime supports it.

```python
from scalar_sdk import APIStatusError

try:
    registry = client.registry.list_all_api_documents()
except APIStatusError as err:
    print(err.status_code, err.message)
    raise
```

Documented error statuses: `400`, `401`, `403`, `404`, `422`, `500`.

<br />

## Client Options

Configure the generated client by setting any of these options when you create it.

```python
from scalar_sdk import Scalar

client = Scalar(
    timeout=60.0,
    max_retries=2,
)
```

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `bearer_auth` | `str \| AuthTokenProvider \| None` | `os.environ.get("BEARER_AUTH")` | Credential for the BearerAuth scheme. |
| `o_auth2` | `str \| AuthTokenProvider \| None` | `os.environ.get("SCALAR_OAUTH_TOKEN")` | Authorization code with PKCE (S256), for apps acting on behalf of a Scalar user. Each scope implies the weaker ones. |
| `base_url` | `str \| httpx.URL \| None` | - | Override the default API base URL. |
| `timeout` | `float \| Timeout \| None` | `60.0` | Maximum time in seconds to wait for a response before aborting a request. |
| `max_retries` | `int` | `2` | Number of retries for temporary failures. |
| `default_headers` | `Mapping[str, str \| Omit] \| None` | - | Headers sent with every request. `{"Authorization": Omit()}` sends every request without that credential header, matched in any case; a value a call sets still wins. |
| `default_query` | `Mapping[str, object] \| None` | - | Query parameters sent with every request. |

<br />

## Retries and Timeouts

Generated clients support request timeouts and retry temporary failures such as network errors, 408, 409, 429, and 5xx responses. Retry delays honor `Retry-After` headers when present. Tune the retry and timeout client options shown above, or override them per request.

<br />

## Raw responses

Prefix a call with `with_raw_response` to get the HTTP response alongside the parsed value. Its `parse()` returns what the ordinary call would have returned:

```python
response = client.with_raw_response.registry.list_all_api_documents()
print(response.status_code, response.headers)
registry = response.parse()
```

`with_streaming_response` returns the same response without reading its body first. Use it as a context manager, and read the body with `read()`, `iter_bytes()` or `parse()` inside the block.

<br />

## Undocumented requests

Every generated method takes `extra_headers`, `extra_query` and `extra_body`, which add headers, query parameters and body properties the document does not describe; values given there win over the method’s own. For an endpoint the SDK has no method for, call the client’s `get`, `post`, `put`, `patch` or `delete` with a path relative to the base URL and the type to parse the response into:

```python
import httpx

response = client.post(
    "/undocumented/endpoint",
    cast_to=httpx.Response,
    body={"name": "value"},
)
print(response.headers)
```

These calls go through the client’s authentication, retries and timeouts like any generated method. `cast_to=httpx.Response` returns the response unparsed; a model class from this package parses the body into it.

<br />

## Logging

- Set the `SCALAR_LOG` environment variable to `info` or `debug` to enable HTTP logging.
- Logs are emitted through the standard `logging` module under the `scalar_sdk` logger.
- Importing the SDK wraps the process's log record factory: records from the SDK, `httpx`, `httpcore`, `hpack` and `websockets` loggers have credential headers, credential query parameters and URL userinfo logged as `***`. A record factory installed later that does not chain to the previous one turns this off.

<br />

## Requirements

- Python 3.9 or newer

Powered by Scalar.
