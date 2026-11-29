# Py-Tools

[English](README.en.md) | 简体中文

Py-Tools 是一个面向 Python 开发者的实用工具集和可复用组件库，提供配置、日志、HTTP、数据库和常用数据处理工具，帮助减少项目中的重复代码。

- Python：`>= 3.9`
- 安装包：`huidevkit`；导入包：`py_tools`
- [发布历史](https://pypi.org/project/huidevkit/#history) · [设计专栏](https://juejin.cn/column/7131286129713610766) · [示例索引](demo/README.md)

## 安装

```bash
pip install huidevkit
```

根据需要安装可选依赖（引号可避免 shell 解释方括号）：

```bash
pip install 'huidevkit[db-orm,db-redis,excel-tools]'
pip install 'huidevkit[all]'
```

| Extra | 用途 |
| --- | --- |
| `db-orm` | SQLAlchemy 异步 ORM 和 MySQL 驱动 |
| `db-redis` | Redis 客户端 |
| `cache-proxy` | Redis、Memcached 和本地缓存依赖 |
| `minio` | MinIO 对象存储客户端 |
| `excel-tools` | Excel 读写依赖 |
| `all` | 上述全部可选依赖 |
| `test` | 测试依赖 |

从 `0.6.0` 起，发布包名由 `hui-tools` 改为 `huidevkit`。代码仍使用 `py_tools` 导入；请从对应子模块导入所需能力。

## 主要能力

- `py_tools.logging`：基于 Loguru 配置日志。
- `py_tools.utils`：配置、时间、文件、编码、JWT、序列化、异步任务、Excel 等工具。
- `py_tools.connections.http`：同步和异步 HTTP 请求、文件上传与流式读取。
- `py_tools.connections.db.mysql`：基于 SQLAlchemy 的异步 MySQL 连接和 CRUD。
- `py_tools.connections.websocket`：异步 WebSocket 客户端和连接、房间管理。
- `py_tools.decorators`：缓存、重试等装饰器。

## 快速开始

### 日志

```python
from pathlib import Path

from py_tools.logging import logger, setup_logging

setup_logging(log_dir=Path("logs"))
logger.info("service started")
```

`setup_logging` 会配置控制台、普通日志和错误日志。更多配置见 [日志示例](demo/logging/logging_demo.py)。

### 配置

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

例如，创建 `config.yaml`：

```yaml
app_port: 8080
debug: false
```

合并优先级为：显式参数 > 环境变量 > `.env` > YAML > 字段默认值。示例中指定的 YAML 文件必须存在；不使用 YAML 时省略 `yaml_file`。`BaseConfigSettings` 默认读取当前目录的 `.env`，也可以通过 `model_config` 调整。详见 [配置示例](demo/utils/config_util_demo.py)。

### HTTP 请求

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

异步客户端默认共享会话；在程序结束时调用 `AsyncHttpClient.close()` 关闭已创建的会话。`.json()`、`.text()`、`.bytes()` 和 `.stream()` 分别读取 JSON、文本、字节和数据流；使用 `.execute()` 获取原始 `aiohttp.ClientResponse` 时，调用方需负责关闭响应。上传和流式读取示例见 [HTTP 示例](demo/connections/http_client_demo.py)。

### MySQL CRUD

先安装 `huidevkit[db-orm]`，并准备 MySQL 数据库。下面的示例创建表并执行一次增查删：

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

运行前创建 `db_demo` 数据库并设置 `DB_USER`、`DB_PASSWORD`。`create_all` 创建缺失的表，不负责迁移已有表结构。事务、查询和更新示例见 [SQLAlchemy 示例](demo/connections/sqlalchemy_demo/)。

## 更多示例

[示例索引](demo/README.md) 包含 WebSocket、编码、文件、JWT、序列化、时间、树结构和 Excel 等示例，以及运行所需的依赖和服务。

## 开发与贡献

```bash
pip install -e '.[test]'
python -m pytest -q
pip install ruff
ruff check .
```

涉及可选模块的测试或示例时，按需安装对应 extra。欢迎通过 Pull Request 提交改进；提交前请运行相关测试和检查。

## 许可证

[Apache License 2.0](LICENSE)
