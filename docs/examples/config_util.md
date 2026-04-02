# ConfigUtil

`ConfigUtil` 用于统一读取环境变量、`.env` 文件、YAML 文件和 Pydantic Settings。

## 优先级

`ConfigUtil.load_merged_settings(...)` 默认使用以下优先级：

`显式传参(kwargs) > 环境变量 > .env > yaml > 默认值`

## 基础用法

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

## 多来源合并

```python
from pydantic_settings import SettingsConfigDict

from py_tools.utils import BaseConfigSettings, ConfigUtil


class AppSettings(BaseConfigSettings):
    app_name: str = "py-tools-demo"
    app_port: int = 8000
    debug: bool = False

    model_config = SettingsConfigDict(env_prefix="", env_file=".env", extra="ignore")


settings = ConfigUtil.load_merged_settings(
    AppSettings,
    yaml_file="config.yaml",
    env_file=".env",
    app_name="runtime-app",
)
print(settings.model_dump())
```

## 直接读取环境变量

```python
from py_tools.utils import ConfigUtil


timeout = ConfigUtil.get_env("REQUEST_TIMEOUT", default=10, value_type=int)
debug = ConfigUtil.get_env("DEBUG", default=False, value_type=bool)
hosts = ConfigUtil.get_env("ALLOWED_HOSTS", default=[], value_type=list[str])
```

## 查找 `.env`

```python
from py_tools.utils import ConfigUtil


env_file = ConfigUtil.find_env_file()
print(env_file)
```

## 读取 YAML

```python
from py_tools.utils import ConfigUtil


yaml_data = ConfigUtil.load_yaml("config.yaml")
print(yaml_data)
```

## 查看有哪些配置

```python
from py_tools.utils import ConfigUtil


settings_desc = ConfigUtil.describe_settings(AppSettings)
print(settings_desc)
```

## 生成 `.env.example`

```python
from py_tools.utils import ConfigUtil


env_example = ConfigUtil.generate_env_example(AppSettings)
print(env_example)
```
