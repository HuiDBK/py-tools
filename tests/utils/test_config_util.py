#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Author: Hui
# @File: test_config_util.py
# @Desc: { config util tests }
# @Date: 2026/04/02
from pydantic import Field
from pydantic_settings import SettingsConfigDict

from py_tools.utils import BaseConfigSettings, ConfigUtil


class DemoSettings(BaseConfigSettings):
    app_name: str = Field(default="py-tools", description="应用名称")
    app_port: int = 8000
    debug: bool = False
    allowed_hosts: list[str] = []

    model_config = SettingsConfigDict(env_prefix="", extra="ignore")


class TestConfigUtil:
    def test_get_env_with_cast(self, monkeypatch):
        monkeypatch.setenv("TEST_TIMEOUT", "30")
        monkeypatch.setenv("TEST_DEBUG", "true")
        monkeypatch.setenv("TEST_HOSTS", '["127.0.0.1", "localhost"]')

        assert ConfigUtil.get_env("TEST_TIMEOUT", value_type=int) == 30
        assert ConfigUtil.get_env("TEST_DEBUG", value_type=bool) is True
        assert ConfigUtil.get_env("TEST_HOSTS", value_type=list[str]) == ["127.0.0.1", "localhost"]

    def test_require_env(self, monkeypatch):
        monkeypatch.delenv("MISSING_ENV", raising=False)

        try:
            ConfigUtil.require_env("MISSING_ENV")
            assert False, "require_env should raise KeyError when env does not exist"
        except KeyError:
            assert True

    def test_find_env_file(self, tmp_path):
        root_dir = tmp_path / "project"
        nested_dir = root_dir / "src" / "service"
        nested_dir.mkdir(parents=True)
        env_file = root_dir / ".env"
        env_file.write_text("APP_NAME=demo\n", encoding="utf-8")

        assert ConfigUtil.find_env_file(nested_dir) == env_file

    def test_load_settings_from_env_file(self, tmp_path, monkeypatch):
        env_file = tmp_path / ".env"
        env_file.write_text(
            'APP_NAME=demo-app\nAPP_PORT=9000\nDEBUG=true\nALLOWED_HOSTS=["127.0.0.1", "localhost"]\n',
            encoding="utf-8",
        )
        monkeypatch.delenv("APP_NAME", raising=False)
        monkeypatch.setenv("APP_PORT", "9100")
        monkeypatch.delenv("DEBUG", raising=False)
        monkeypatch.delenv("ALLOWED_HOSTS", raising=False)

        settings = ConfigUtil.load_settings(DemoSettings, env_file=env_file)

        assert settings.app_name == "demo-app"
        assert settings.app_port == 9100
        assert settings.debug is True
        assert settings.allowed_hosts == ["127.0.0.1", "localhost"]
        assert ConfigUtil.settings_to_dict(settings)["app_name"] == "demo-app"

    def test_load_yaml(self, tmp_path):
        yaml_file = tmp_path / "config.yaml"
        yaml_file.write_text(
            "app_name: yaml-app\napp_port: 7000\ndebug: false\nallowed_hosts:\n  - yaml.local\n",
            encoding="utf-8",
        )

        yaml_data = ConfigUtil.load_yaml(yaml_file)

        assert yaml_data["app_name"] == "yaml-app"
        assert yaml_data["app_port"] == 7000
        assert yaml_data["allowed_hosts"] == ["yaml.local"]

    def test_merge_sources(self):
        base_data = {"service": {"host": "127.0.0.1", "port": 8000}, "debug": False}
        override_data = {"service": {"port": 9000}, "debug": True}

        merged_data = ConfigUtil.merge_sources(base_data, override_data)

        assert merged_data == {"service": {"host": "127.0.0.1", "port": 9000}, "debug": True}

    def test_load_merged_settings(self, tmp_path, monkeypatch):
        yaml_file = tmp_path / "config.yaml"
        env_file = tmp_path / ".env"
        yaml_file.write_text(
            "app_name: yaml-app\napp_port: 7000\ndebug: false\nallowed_hosts:\n  - yaml.local\n",
            encoding="utf-8",
        )
        env_file.write_text('APP_PORT=8000\nDEBUG=true\nALLOWED_HOSTS=["dotenv.local"]\n', encoding="utf-8")

        monkeypatch.delenv("APP_NAME", raising=False)
        monkeypatch.setenv("APP_PORT", "9000")
        monkeypatch.delenv("DEBUG", raising=False)
        monkeypatch.delenv("ALLOWED_HOSTS", raising=False)

        settings = ConfigUtil.load_merged_settings(
            DemoSettings,
            yaml_file=yaml_file,
            env_file=env_file,
            app_name="kwargs-app",
        )

        assert settings.app_name == "kwargs-app"
        assert settings.app_port == 9000
        assert settings.debug is True
        assert settings.allowed_hosts == ["dotenv.local"]

    def test_describe_settings(self):
        settings_desc = ConfigUtil.describe_settings(DemoSettings)
        app_name_desc = next(item for item in settings_desc if item["field"] == "app_name")
        app_port_desc = next(item for item in settings_desc if item["field"] == "app_port")

        assert app_name_desc["env"] == "APP_NAME"
        assert app_name_desc["type"] == "str"
        assert app_name_desc["required"] is False
        assert app_name_desc["default"] == "py-tools"
        assert app_name_desc["description"] == "应用名称"
        assert app_port_desc["env"] == "APP_PORT"

    def test_generate_env_example(self):
        env_example = ConfigUtil.generate_env_example(DemoSettings)

        assert "# str | default='py-tools' | 应用名称" in env_example
        assert "APP_NAME=py-tools" in env_example
        assert "APP_PORT=8000" in env_example
        assert 'ALLOWED_HOSTS=[]' in env_example
