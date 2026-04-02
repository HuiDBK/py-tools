#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Author: Hui
# @File: test_encode_util.py
# @Desc: { test encode util }
# @Date: 2026/04/02
import base64
import hashlib
import hmac

import pytest

from py_tools.utils import EncodeUtil


class TestEncodeUtil:
    def test_base64_encode_decode(self):
        text = "py-tools"

        encoded = EncodeUtil.base64_encode(text)

        assert encoded == base64.b64encode(text.encode("utf-8")).decode("utf-8")
        assert EncodeUtil.base64_decode(encoded) == text
        assert EncodeUtil.base64_decode_bytes(encoded) == b"py-tools"

    def test_urlsafe_base64_encode_decode(self):
        text = "a+b/c="

        encoded = EncodeUtil.urlsafe_base64_encode(text)

        assert EncodeUtil.urlsafe_base64_decode(encoded) == text
        assert EncodeUtil.urlsafe_base64_decode_bytes(encoded) == text.encode("utf-8")

    def test_hex_encode_decode(self):
        text = "hello"

        encoded = EncodeUtil.hex_encode(text)

        assert encoded == "68656c6c6f"
        assert EncodeUtil.hex_decode(encoded) == text
        assert EncodeUtil.hex_decode_bytes(encoded) == b"hello"

    def test_hash_digest(self):
        text = "py-tools"

        assert EncodeUtil.md5(text) == hashlib.md5(text.encode("utf-8")).hexdigest()
        assert EncodeUtil.sha1(text) == hashlib.sha1(text.encode("utf-8")).hexdigest()
        assert EncodeUtil.sha256(text) == hashlib.sha256(text.encode("utf-8")).hexdigest()
        assert EncodeUtil.sha512(text) == hashlib.sha512(text.encode("utf-8")).hexdigest()

    def test_hmac_sha256(self):
        secret = "demo-secret"
        text = "payload"
        raw_digest = hmac.new(secret.encode("utf-8"), text.encode("utf-8"), digestmod=hashlib.sha256).digest()

        assert EncodeUtil.hmac_sha256(secret, text) == raw_digest.hex()
        assert EncodeUtil.hmac_sha256(secret, text, return_base64=True) == base64.b64encode(raw_digest).decode("utf-8")

    def test_file_digest(self, tmp_path):
        file_path = tmp_path / "demo.txt"
        file_path.write_text("encode-util", encoding="utf-8")
        file_bytes = file_path.read_bytes()

        assert EncodeUtil.file_md5(file_path) == hashlib.md5(file_bytes).hexdigest()
        assert EncodeUtil.file_sha256(file_path) == hashlib.sha256(file_bytes).hexdigest()

    def test_invalid_input_type(self):
        with pytest.raises(TypeError):
            EncodeUtil.base64_encode(123)
