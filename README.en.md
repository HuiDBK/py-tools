# Py-Tools

English | [简体中文](README.md)

Py-Tools is a collection of reusable Python utilities and components for configuration, logging, HTTP, databases, and common data processing tasks.

- Python: `>= 3.9`
- Distribution: `huidevkit`; import package: `py_tools`
- [Release history](https://pypi.org/project/huidevkit/#history) · [Design articles (Chinese)](https://juejin.cn/column/7131286129713610766) · [Example index](demo/README.en.md)

## Installation

```bash
pip install huidevkit
```

Install optional dependencies as needed (quotes prevent the shell from interpreting brackets):

```bash
pip install 'huidevkit[db-orm,db-redis,excel-tools]'
pip install 'huidevkit[all]'
```

| Extra | Purpose |
| --- | --- |
| `db-orm` | SQLAlchemy async ORM and MySQL driver |
| `db-redis` | Redis client |
| `cache-proxy` | Redis, Memcached, and local cache dependencies |
| `minio` | MinIO object storage client |
| `excel-tools` | Excel reading and writing dependencies |
| `all` | All optional dependencies above |
| `test` | Test dependencies |

The distribution was renamed from `hui-tools` to `huidevkit` in version `0.6.0`. The Python package is still imported as `py_tools`; import the required components from their submodules.

## Features

- `py_tools.logging`: Loguru-based logging configuration.
- `py_tools.utils`: configuration, time, files, encoding, JWT, serialization, async tasks, Excel, and other utilities.
- `py_tools.connections.http`: synchronous and asynchronous HTTP requests, uploads, and streaming.
- `py_tools.connections.db.mysql`: asynchronous MySQL connections and CRUD using SQLAlchemy.
- `py_tools.connections.websocket`: asynchronous WebSocket client, connection and room management.
- `py_tools.decorators`: caching, retry, and other decorators.

## Quick start

### Logging

```python
from pathlib import Path

from py_tools.logging import logger, setup_logging

setup_logging(log_dir=Path("logs"))
logger.info("service started")
```

`setup_logging` configures console, general, and error logs. See the [logging example](demo/logging/logging_demo.py) for more options.

### Configuration

```python
from py_tools.utils import BaseConfigSettings, ConfigUtil


class AppSettings(BaseConfigSettings):
    app_name: str = "my-app"
    app_port: int = 8000
    debug: bool = False


settings = ConfigUtil.load_merged_settings(
    AppSettings,
    yaml_file="config.yaml",
    env_file=".env",
    app_name="runtime-app",
)
print(settings.app_name, settings.app_port)
```

For example, create `config.yaml`:

```yaml
app_port: 8080
debug: false
```

Precedence is: explicit arguments > environment variables > `.env` > YAML > field defaults. The specified YAML file must exist; omit `yaml_file` if it is not needed. `BaseConfigSettings` reads `.env` from the current directory by default; use `model_config` to change that. See the [configuration example](demo/utils/config_util_demo.py).

### HTTP requests

```python
import asyncio

from py_tools.connections.http import AsyncHttpClient, HttpClient


async def main():
    try:
        data = await AsyncHttpClient().get("https://httpbin.org/get", params={"name": "hui"}).json()
        print(data["args"])
    finally:
        await AsyncHttpClient.close()


print(HttpClient().get("https://httpbin.org/get").response.status_code)
asyncio.run(main())
```

The async client shares a session by default; call `AsyncHttpClient.close()` at shutdown to close created sessions. `.json()`, `.text()`, `.bytes()`, and `.stream()` read JSON, text, bytes, and a stream respectively. When using `.execute()` to obtain the raw `aiohttp.ClientResponse`, the caller must close the response. See the [HTTP example](demo/connections/http_client_demo.py) for uploads and streaming.

### MySQL CRUD

Install `huidevkit[db-orm]` and prepare a MySQL database. This example creates a table and adds, queries, and deletes a row:

```python
import asyncio
import os

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from py_tools.connections.db.mysql import BaseOrmTable, DBManager, SQLAlchemyManager


class UserFile(BaseOrmTable):
    __tablename__ = "user_file"
    filename: Mapped[str] = mapped_column(String(100), default="")


class UserFileManager(DBManager):
    orm_table = UserFile


async def main():
    db = SQLAlchemyManager(
        host="127.0.0.1", port=3306, user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"], db_name="db_demo",
    )
    engine = db.init_mysql_engine()
    DBManager.init_db_client(db)
    try:
        async with DBManager.connection() as conn:
            await conn.run_sync(BaseOrmTable.metadata.create_all)
        manager = UserFileManager()
        file_id = await manager.add({"filename": "demo.txt"})
        print(await manager.query_by_id(file_id))
        await manager.delete_by_id(file_id)
    finally:
        await engine.dispose()


asyncio.run(main())
```

Create the `db_demo` database and set `DB_USER` and `DB_PASSWORD` before running. `create_all` creates missing tables; it does not migrate existing schemas. See the [SQLAlchemy examples](demo/connections/sqlalchemy_demo/) for transactions, queries, and updates.

## More examples

The [example index](demo/README.en.md) covers WebSocket, encoding, files, JWT, serialization, time, trees, and Excel, including the dependencies and services required to run them.

## Development and contributions

```bash
pip install -e '.[test]'
python -m pytest -q
pip install ruff
ruff check .
```

Install the relevant extras when testing or running optional modules. Contributions via pull requests are welcome; run the relevant tests and checks before submitting.

## License

[Apache License 2.0](LICENSE)
