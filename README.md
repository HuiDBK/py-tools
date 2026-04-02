# Py-Tools

> Py-Tools 是一个实用的 Python 工具集和可复用组件库，旨在简化常见任务，提高 Python 项目的开发效率。
> 
> 设计细节请移步到掘金查看：https://juejin.cn/column/7131286129713610766

## 安装
- 环境要求：python version >= 3.9
- 历史版本记录：https://pypi.org/project/huidevkit/#history

> 根据 [PEP 625](https://peps.python.org/pep-0625/) 要求，从 0.6.0 版本开始，将包名从 `hui-tools` 改成了 `huidevkit`， 历史版本的包名仍然可用，但是不推荐使用。

### 默认安装
```python
pip install huidevkit
```
默认安装如下功能可以使用
- 时间工具类
- 配置工具类
- http客户端
- 同步异步互转装饰器
- 常用枚举
- pydantic
- loguru的日志器
- jwt工具类
- 等...

### 全部安装
```python
pip install huidevkit[all]
```

### 可选安装
```python
pip install huidevkit[db-orm, db-redis, excel-tools]
```

可选参数参考：
```python
extras_require = {
    "db-orm": ["sqlalchemy[asyncio]==2.0.20", "aiomysql==0.2.0"],
    "db-redis": ["redis>=4.5.4"],
    "cache-proxy": ["redis>=4.5.4", "python-memcached==1.62", "cacheout==0.14.1"],
    "minio": ["minio==7.1.17"],
    "excel-tools": ["pandas==2.0.3", "openpyxl==3.0.10"],
    "test": ["pytest==7.3.1"],
}
```

### 简单使用
> 顶层 `py_tools` 包默认不聚合所有子模块，请从对应子模块导入
> README 只保留经典常用示例，详细示例请查看 `docs/examples/` 和 `demo/`

生成python web项目结构模板
```bash
py_tools make_project WebDemo
```

快速配置项目日志
```python
from py_tools.constants import BASE_DIR
from py_tools.logging import logger, setup_logging


def main():
    setup_logging(log_dir=BASE_DIR / "logs")
    logger.info("use log dir")
    logger.error("test error")


if __name__ == '__main__':
    main()
```

统一读取配置
```python
from pydantic_settings import SettingsConfigDict

from py_tools.utils import BaseConfigSettings, ConfigUtil


class AppSettings(BaseConfigSettings):
    app_name: str = "py-tools-demo"
    app_port: int = 8000
    debug: bool = False

    model_config = SettingsConfigDict(env_prefix="", env_file=".env", extra="ignore")


settings = ConfigUtil.load_settings(AppSettings)
print(settings.app_name)
print(settings.app_port)
print(settings.debug)
```

多来源合并配置
```python
settings = ConfigUtil.load_merged_settings(
    AppSettings,
    yaml_file="config.yaml",
    env_file=".env",
    app_name="runtime-app",
)
print(settings.model_dump())
```

优先级
- `显式传参(kwargs) > 环境变量 > .env > yaml > 默认值`

查看配置说明 / 生成 `.env.example`
```python
print(ConfigUtil.describe_settings(AppSettings))
print(ConfigUtil.generate_env_example(AppSettings))
```

编码与摘要工具
```python
from py_tools.utils import EncodeUtil


print(EncodeUtil.base64_encode("py-tools"))
print(EncodeUtil.sha256("py-tools"))
print(EncodeUtil.hmac_sha256("secret", "payload"))
```

HTTP 客户端
```python
import asyncio

from py_tools.connections.http import AsyncHttpClient


async def main():
    text_data = await AsyncHttpClient().get("https://httpbin.org/get", params={"from": "py-tools"}).text()
    print(text_data)


if __name__ == "__main__":
    asyncio.run(main())
```

更多示例
- [ConfigUtil 详细示例](docs/examples/config_util.md)
- [EncodeUtil 详细示例](docs/examples/encode_util.md)
- [HTTP Client 详细示例](docs/examples/http_client.md)
- [MySQL ORM 详细示例](docs/examples/mysql_orm.md)
- [WebSocket 详细示例](docs/examples/websocket.md)
- [示例索引](docs/examples/README.md)
- [代码示例目录](demo/)

## 开发与验证

安装测试依赖
```bash
pip install -e .[test]
```

执行检查
```bash
python -m pytest -q
ruff check .
```

## Todo List

### 连接客户端
1. [x] http 同步异步客户端
2. [x] MySQL 客户端 - SQLAlchemy-ORM 封装
3. [x] Redis 客户端
4. [x] Minio 客户端 
5. 消息队列客户端，rabbitmq、kafka（规划中，当前未作为稳定公共 API 开放）
6. [x] websocket 异步客户端与房间广播管理

### 工具类
- [x] 同异步函数转化工具类
- [x] excel 工具类
- [x] 文件 工具类
- [x] 实用函数工具模块
- [x] 数据掩码工具类
- [x] 常用正则工具类
- [x] 时间工具类
- [x] 树结构转换工具类
- [x] pydantic model 、dataclass 与 SQLALChemy table 序列化与反序列工具类
- 认证相关工具类
  - [x] JWT 工具类
- [x] 图片操作工具类
- 邮件服务工具类
- [x] 配置解析工具类
- 编码工具类，统一 base64、md5等编码入口
- 加密工具类

### 装饰器
1. [x] 超时装饰器
2. [x] 重试装饰器
3. [x] 缓存装饰器
4. [x] 异步执行装饰器

### 枚举
1. [x] 通用枚举类封装
2. [x] 错误码枚举封装
3. [x] 常用枚举

### 异常
1. [x] 业务异常类封装

### 日志
1. [x] logger 日志器（loguru）
2. [x] 快速配置项目日志函数

## 工程目录结构

```
py-tools/
    ├── py_tools/
    │   ├── chatbot/
    │   ├── connections/
    │   ├── constants/
    │   ├── data_schemas/
    │   ├── decorators/
    │   ├── enums/
    │   ├── exceptions/
    │   ├── meta_cls/
    │   └── utils/
    ├── docs/
    ├── demo/
    ├── tests/
    ├── .gitignore
    ├── LICENSE
    ├── README.md
    └── requirements.txt
```



### 项目模块

- **chatbot**: 用于构建和管理聊天机器人互动的工具集。
- **connections**: 用于连接各种服务和 API 的连接管理工具。
- **constants**: Python 项目中常用的常量。
- **data_schemas**: 用于处理结构化数据的数据模型及相关工具。
- **decorators**: 一系列有用的装饰器，用以增强函数和方法。
- **enums**: 定义常用枚举类型，方便在项目中使用。
- **exceptions**: 自定义异常类，用于项目中的错误处理。
- **meta_cls**: 元类和元编程相关的工具和技术。
- **utils**: 包含各种实用函数和工具，用于简化日常编程任务。



### 项目文档

在 `docs` 目录下存放一些项目相关文档。



### 示例

在 `demo` 目录下，您可以找到一些使用 Py-Tools 的示例代码，这些代码展示了如何使用这些工具集实现实际项目中的任务。

demo：https://github.com/HuiDBK/py-tools/tree/master/demo

### 测试

在 `tests` 目录下，包含了针对 Py-Tools 的各个组件的单元测试。通过运行这些测试，您可以确保工具集在您的环境中正常工作。



## 一起贡献
> 欢迎您对本项目进行贡献。请在提交 Pull Request 之前阅读项目的贡献指南，并确保您的代码符合项目的代码风格。

1. Fork后克隆本项目到本地：
```bash
git clone https://github.com/<github_name>/py-tools.git
```

2. 安装依赖:
```python
pip install -r requirements.txt
```

3. 配置python代码风格检查到 git hook 中

安装 pre-commit
```python
pip install pre-commit
```

再项目目录下执行
```python
pre-commit install
```
安装成功后 git commit 后会提前进行代码检查

4. 提PR
