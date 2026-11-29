# Example index

English | [简体中文](README.md) · [Project home](../README.en.md)

Install the project and run examples from the repository root. For example:

```bash
pip install -e .
python demo/logging/logging_demo.py
python demo/utils/config_util_demo.py
python demo/connections/http_client_demo.py
```

The HTTP example requires network access. Its upload function is not called by default and requires a local upload service when enabled. Examples may read or generate files under `demo/data/`.

## Core examples

- [Logging](logging/logging_demo.py): logging setup.
- [Configuration](utils/config_util_demo.py): loading, merging, and describing settings.
- [HTTP](connections/http_client_demo.py): synchronous and asynchronous requests, uploads, and streaming.
- [SQLAlchemy](connections/sqlalchemy_demo/): async ORM, transactions, and CRUD.
- [Async utilities](utils/async_util_demo.py): scheduling synchronous and asynchronous tasks.

## Other examples

- [WebSocket](connections/websocket_demo.py): client and hub.
- [FastAPI WebSocket](connections/fastapi_websocket_demo.py): FastAPI integration with `WebSocketHub`.
- [Encoding](utils/encode_util_demo.py): Base64, digests, and file hashes.
- [Files and images](utils/file_util_demo.py): file and image processing.
- [JWT](utils/jwt_util_demo.py): generating and parsing JWTs.
- [Serialization](utils/serializer_util_demo.py): serializing and deserializing objects.
- [Time](utils/time_util_demo.py): formatting and calculations.
- [Trees](utils/tree_util_demo.py): tree conversions.
- [Excel](utils/excel_util_demo.py): reading and writing Excel files.
- [Decorators](decorators/) · [Singleton](meta_cls/singleton_demo.py).

## Additional setup

- The SQLAlchemy example requires `pip install -e '.[db-orm]'`, MySQL and a database. Adjust the connection settings in the example for your environment. Run `PYTHONPATH=demo python demo/connections/sqlalchemy_demo/demo.py` from the repository root. It creates tables and changes data; some queries depend on existing records, so use a dedicated test database.
- The WebSocket client example runs only the hub portion by default; enabling the client requires a compatible WebSocket service.
- The FastAPI example is an ASGI app. Install FastAPI and an ASGI server separately, for example `pip install fastapi uvicorn`, then run `uvicorn demo.connections.fastapi_websocket_demo:app`.
- The Excel example requires `pip install -e '.[excel-tools]'`.
