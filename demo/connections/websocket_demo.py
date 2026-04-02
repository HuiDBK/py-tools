#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Author: Hui
# @Desc: { websocket客户端与房间广播案例 }
# @Date: 2026/04/02
import asyncio

from py_tools.connections.websocket import AsyncWebSocketClient, WebSocketHub
from py_tools.logging import logger


async def websocket_client_demo():
    async with AsyncWebSocketClient("ws://localhost:8000/ws", heartbeat=30) as client:
        await client.send_json({"event": "ping"})
        response = await client.recv_json()
        logger.debug(f"response {response}")


async def websocket_hub_demo():
    hub = WebSocketHub()
    logger.debug("hub ready")
    logger.debug(f"hub {hub}")


async def main():
    await websocket_hub_demo()
    # 启动本地 websocket 服务后取消注释
    # await websocket_client_demo()


if __name__ == "__main__":
    asyncio.run(main())
