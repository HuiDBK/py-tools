#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Author: Hui
# @Desc: { 配置工具类案例 }
# @Date: 2026/04/02
from pydantic_settings import SettingsConfigDict

from py_tools.utils import BaseConfigSettings, ConfigUtil


class AppSettings(BaseConfigSettings):
    app_name: str = "py-tools-demo"
    app_port: int = 8000
    debug: bool = False

    model_config = SettingsConfigDict(env_prefix="", env_file=".env", extra="ignore")


def config_util_demo():
    settings = ConfigUtil.load_settings(AppSettings)

    print("app_name:", settings.app_name)
    print("app_port:", settings.app_port)
    print("debug:", settings.debug)
    print("settings dict:", ConfigUtil.settings_to_dict(settings))


def merged_config_demo():
    yaml_file = ConfigUtil.find_env_file(filename="config.yaml")
    env_file = ConfigUtil.find_env_file()
    settings = ConfigUtil.load_merged_settings(
        AppSettings,
        yaml_file=yaml_file,
        env_file=env_file,
        app_name="runtime-app",
    )
    print("merged app_name:", settings.app_name)
    print("merged app_port:", settings.app_port)
    print("merged debug:", settings.debug)


def describe_settings_demo():
    print("settings describe:", ConfigUtil.describe_settings(AppSettings))
    print(".env.example:\n", ConfigUtil.generate_env_example(AppSettings))


def main():
    config_util_demo()
    merged_config_demo()
    describe_settings_demo()


if __name__ == "__main__":
    main()
