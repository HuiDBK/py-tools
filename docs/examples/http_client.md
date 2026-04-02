# HTTP Client

## 异步调用

```python
import asyncio

from py_tools.connections.http import AsyncHttpClient


async def main():
    url = "https://httpbin.org/get"
    text_data = await AsyncHttpClient().get(url, params={"from": "py-tools"}).text()
    print(text_data)


if __name__ == "__main__":
    asyncio.run(main())
```

## 上传文件

```python
import asyncio

from py_tools.connections.http import AsyncHttpClient


async def main():
    async with AsyncHttpClient() as client:
        resp = await client.upload_file("https://httpbin.org/post", file="demo.txt").json()
        print(resp)


if __name__ == "__main__":
    asyncio.run(main())
```
