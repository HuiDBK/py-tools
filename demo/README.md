# 示例索引

[English](README.en.md) | 简体中文 · [项目首页](../README.md)

安装项目后，在仓库根目录运行示例。例如：

```bash
pip install -e .
python demo/logging/logging_demo.py
python demo/utils/config_util_demo.py
python demo/connections/http_client_demo.py
```

HTTP 示例需要网络连接；它的上传函数默认未调用，启用时需要本地上传服务。示例可能读取或生成 `demo/data/` 下的文件。

## 核心示例

- [日志](logging/logging_demo.py)：日志初始化。
- [配置](utils/config_util_demo.py)：配置读取、多来源合并和配置描述。
- [HTTP](connections/http_client_demo.py)：同步和异步请求、上传文件、流式读取。
- [SQLAlchemy](connections/sqlalchemy_demo/)：异步 ORM、事务和 CRUD。
- [异步工具](utils/async_util_demo.py)：同步异步任务调度。

## 其他示例

- [WebSocket](connections/websocket_demo.py)：客户端和 Hub。
- [FastAPI WebSocket](connections/fastapi_websocket_demo.py)：FastAPI 与 `WebSocketHub` 集成。
- [编码](utils/encode_util_demo.py)：Base64、摘要和文件哈希。
- [文件与图片](utils/file_util_demo.py)：文件与图片处理。
- [JWT](utils/jwt_util_demo.py)：JWT 生成与解析。
- [序列化](utils/serializer_util_demo.py)：对象序列化与反序列化。
- [时间](utils/time_util_demo.py)：时间格式化与计算。
- [树结构](utils/tree_util_demo.py)：树结构转换。
- [Excel](utils/excel_util_demo.py)：Excel 读写。
- [装饰器](decorators/) · [单例](meta_cls/singleton_demo.py)。

## 额外准备

- SQLAlchemy 示例需要安装 `pip install -e '.[db-orm]'`，准备 MySQL 和数据库，并按本地环境修改示例中的连接配置。从仓库根目录使用 `PYTHONPATH=demo python demo/connections/sqlalchemy_demo/demo.py` 运行；示例会创建表并修改数据，部分查询依赖已有记录，建议使用专用测试库。
- WebSocket 客户端示例默认只运行 Hub 部分；启用客户端部分时需要匹配的 WebSocket 服务。
- FastAPI 示例是 ASGI 应用，需要另行安装 FastAPI 和 ASGI 服务器，例如 `pip install fastapi uvicorn`，然后运行 `uvicorn demo.connections.fastapi_websocket_demo:app`。
- Excel 示例需要安装 `pip install -e '.[excel-tools]'`。
