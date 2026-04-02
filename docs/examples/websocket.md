# WebSocket

## 异步客户端

```python
import asyncio

from py_tools.connections.websocket import AsyncWebSocketClient


async def main():
    async with AsyncWebSocketClient("ws://localhost:8000/ws/demo", heartbeat=30) as client:
        await client.send_json({"event": "ping"})
        data = await client.recv_json()
        print(data)


if __name__ == "__main__":
    asyncio.run(main())
```

## FastAPI 接入示例

`WebSocketHub` 可以直接管理 FastAPI 的 `WebSocket` 对象，因为它本身提供了 `send_json()` 方法。

运行前请自行安装：

```bash
pip install fastapi uvicorn
```

示例文件见：

- `demo/connections/fastapi_websocket_demo.py`

核心接入方式如下：

```python
from fastapi import FastAPI, WebSocket, WebSocketDisconnect

from py_tools.connections.websocket import WebSocketHub

app = FastAPI()
hub = WebSocketHub()


@app.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: str):
    await websocket.accept()
    await hub.register(client_id, websocket)

    try:
        while True:
            payload = await websocket.receive_json()
            event = payload.get("event")
            room_id = payload.get("room_id")
            data = payload.get("data") or {}

            if event == "join_room":
                await hub.join_room(client_id, room_id)
                await websocket.send_json({"event": "join_room_ack", "room_id": room_id})
                continue

            if event == "room_message":
                await hub.broadcast_room(
                    room_id,
                    {
                        "event": "room_message",
                        "room_id": room_id,
                        "data": {
                            "client_id": client_id,
                            "message": data.get("message"),
                        },
                    },
                )
                continue
    except WebSocketDisconnect:
        await hub.unregister(client_id)
```

启动方式：

```bash
uvicorn demo.connections.fastapi_websocket_demo:app --reload
```

推荐消息格式：

```json
{
  "event": "join_room",
  "room_id": "room-a",
  "data": {}
}
```

```json
{
  "event": "room_message",
  "room_id": "room-a",
  "data": {
    "message": "hello room"
  }
}
```

当前示例覆盖的能力：

- 连接注册与断开清理
- 加入房间
- 离开房间
- 房间广播
- 全局广播
