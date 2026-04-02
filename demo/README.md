# Demo

仓库中的示例统一收敛到 `demo/` 目录。

## 核心示例

- [logging/logging_demo.py](./logging/logging_demo.py)：日志初始化
- [utils/config_util_demo.py](./utils/config_util_demo.py)：配置读取、多来源合并、配置描述
- [connections/http_client_demo.py](./connections/http_client_demo.py)：同步/异步 HTTP、上传文件、流式读取
- [connections/sqlalchemy_demo/](./connections/sqlalchemy_demo/)：SQLAlchemy ORM 初始化与表结构示例
- [utils/async_util_demo.py](./utils/async_util_demo.py)：同步异步任务调度

## 补充示例

- [connections/websocket_demo.py](./connections/websocket_demo.py)：WebSocket 客户端与 Hub 基础用法
- [connections/fastapi_websocket_demo.py](./connections/fastapi_websocket_demo.py)：FastAPI 与 `WebSocketHub` 集成
- [utils/encode_util_demo.py](./utils/encode_util_demo.py)：Base64、摘要、文件哈希
- [utils/file_util_demo.py](./utils/file_util_demo.py)：文件与图片处理
- [utils/jwt_util_demo.py](./utils/jwt_util_demo.py)：JWT 生成与解析
- [utils/serializer_util_demo.py](./utils/serializer_util_demo.py)：对象序列化与反序列化
- [utils/time_util_demo.py](./utils/time_util_demo.py)：时间格式化与时间计算
- [utils/tree_util_demo.py](./utils/tree_util_demo.py)：树结构转换
- [utils/excel_util_demo.py](./utils/excel_util_demo.py)：Excel 读写

## 使用方式

建议优先从核心示例开始。大部分示例都可以直接运行，例如：

```bash
python demo/logging/logging_demo.py
python demo/utils/config_util_demo.py
python demo/connections/http_client_demo.py
```

部分示例依赖外部服务或额外依赖：

- `connections/http_client_demo.py` 的上传示例需要本地 HTTP 服务
- `connections/websocket_demo.py` 和 `connections/fastapi_websocket_demo.py` 需要本地 WebSocket 服务
- `connections/sqlalchemy_demo/` 需要 MySQL 与 `db-orm` 相关依赖
