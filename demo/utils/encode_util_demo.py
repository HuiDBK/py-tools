#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Author: Hui
# @Desc: { 编码工具类案例 }
# @Date: 2026/04/02
from pathlib import Path

from py_tools.utils import EncodeUtil


def base64_demo():
    text = "py-tools"
    encoded = EncodeUtil.base64_encode(text)

    print("base64 encoded:", encoded)
    print("base64 decoded:", EncodeUtil.base64_decode(encoded))


def digest_demo():
    text = "py-tools"

    print("md5:", EncodeUtil.md5(text))
    print("sha256:", EncodeUtil.sha256(text))
    print("hmac sha256:", EncodeUtil.hmac_sha256("secret", text))


def file_digest_demo():
    file_path = Path(__file__)
    print("file md5:", EncodeUtil.file_md5(file_path))
    print("file sha256:", EncodeUtil.file_sha256(file_path))


def main():
    base64_demo()
    digest_demo()
    file_digest_demo()


if __name__ == "__main__":
    main()
