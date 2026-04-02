#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Author: Hui
# @File: test_websocket.py
# @Desc: { websocket tests }
# @Date: 2026/04/02
import asyncio
from types import SimpleNamespace
from unittest.mock import ANY, AsyncMock

from aiohttp import WSMsgType

from py_tools.connections.websocket import AsyncWebSocketClient, WebSocketHub


class FakeWebSocket:
    def __init__(self):
        self.closed = False
        self.send_json = AsyncMock()
        self.send_str = AsyncMock()
        self.send_bytes = AsyncMock()
        self.ping = AsyncMock()
        self.receive = AsyncMock()
        self.close = AsyncMock(side_effect=self._close)
        self._messages = []

    async def _close(self):
        self.closed = True

    def set_messages(self, messages):
        self._messages = list(messages)

    def __aiter__(self):
        async def generator():
            for message in self._messages:
                yield message

        return generator()


class FakeSession:
    def __init__(self, websocket: FakeWebSocket):
        self.websocket = websocket
        self.closed = False
        self.ws_connect = AsyncMock(return_value=websocket)
        self.close = AsyncMock(side_effect=self._close)

    async def _close(self):
        self.closed = True


class TestAsyncWebSocketClient:
    def test_send_and_recv_json(self):
        async def run():
            mock_ws = FakeWebSocket()
            mock_ws.receive.return_value = SimpleNamespace(type=WSMsgType.TEXT, data='{"ok": true}')
            mock_session = FakeSession(mock_ws)

            client = AsyncWebSocketClient("ws://example.com/ws", session=mock_session, heartbeat=30)
            await client.connect()
            await client.send_json({"ping": 1})
            data = await client.recv_json()
            await client.close()

            mock_session.ws_connect.assert_awaited_once_with("ws://example.com/ws", heartbeat=30)
            mock_ws.send_json.assert_awaited_once_with({"ping": 1}, dumps=ANY)
            assert data == {"ok": True}
            mock_ws.close.assert_awaited_once()

        asyncio.run(run())

    def test_iter_messages(self):
        async def run():
            mock_ws = FakeWebSocket()
            mock_ws.set_messages(
                [
                    SimpleNamespace(type=WSMsgType.TEXT, data="room-1"),
                    SimpleNamespace(type=WSMsgType.TEXT, data="room-2"),
                ]
            )
            mock_session = FakeSession(mock_ws)

            client = AsyncWebSocketClient("ws://example.com/ws", session=mock_session)
            result = []
            async for message in client.iter_messages():
                result.append(message.data)

            assert result == ["room-1", "room-2"]

        asyncio.run(run())


class TestWebSocketHub:
    def test_room_broadcast_and_cleanup(self):
        async def run():
            hub = WebSocketHub()
            ws_1 = AsyncMock()
            ws_2 = AsyncMock()
            ws_3 = AsyncMock()

            await hub.register("u1", ws_1)
            await hub.register("u2", ws_2)
            await hub.register("u3", ws_3)
            await hub.join_room("u1", "room-a")
            await hub.join_room("u2", "room-a")
            await hub.join_room("u3", "room-b")

            await hub.broadcast_room("room-a", {"event": "room.message"})

            ws_1.send_json.assert_awaited_once_with({"event": "room.message"})
            ws_2.send_json.assert_awaited_once_with({"event": "room.message"})
            ws_3.send_json.assert_not_called()

            ws_2.send_json.reset_mock()
            ws_2.send_json.side_effect = RuntimeError("broken")
            await hub.broadcast_room("room-a", {"event": "room.message.2"})

            assert "u2" not in hub.client_map
            assert await hub.get_room_members("room-a") == {"u1"}

        asyncio.run(run())

    def test_send_to_missing_client(self):
        async def run():
            hub = WebSocketHub()
            try:
                await hub.send_to_client("missing", {"event": "ping"})
                assert False, "send_to_client should raise KeyError when client does not exist"
            except KeyError:
                assert True

        asyncio.run(run())
