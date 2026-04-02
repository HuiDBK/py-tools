# EncodeUtil

`EncodeUtil` 用于统一常见编码、摘要和签名入口，减少业务代码里对 `base64`、`hashlib`、`hmac` 的重复处理。

## Base64 编码

```python
from py_tools.utils import EncodeUtil


text = "py-tools"
encoded = EncodeUtil.base64_encode(text)
decoded = EncodeUtil.base64_decode(encoded)

print(encoded)
print(decoded)
```

## URL 安全 Base64

```python
from py_tools.utils import EncodeUtil


encoded = EncodeUtil.urlsafe_base64_encode("a+b/c=")
decoded = EncodeUtil.urlsafe_base64_decode(encoded)

print(encoded)
print(decoded)
```

## 十六进制编解码

```python
from py_tools.utils import EncodeUtil


hex_str = EncodeUtil.hex_encode("hello")
text = EncodeUtil.hex_decode(hex_str)

print(hex_str)
print(text)
```

## 摘要算法

```python
from py_tools.utils import EncodeUtil


print(EncodeUtil.md5("py-tools"))
print(EncodeUtil.sha256("py-tools"))
print(EncodeUtil.sha512("py-tools"))
```

## HMAC 签名

```python
from py_tools.utils import EncodeUtil


sign_hex = EncodeUtil.hmac_sha256("secret", "payload")
sign_b64 = EncodeUtil.hmac_sha256("secret", "payload", return_base64=True)

print(sign_hex)
print(sign_b64)
```

## 文件摘要

```python
from py_tools.utils import EncodeUtil


print(EncodeUtil.file_md5("demo.txt"))
print(EncodeUtil.file_sha256("demo.txt"))
```
