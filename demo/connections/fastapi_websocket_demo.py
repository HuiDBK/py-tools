#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @Author: Hui
# @Desc: { FastAPI websocket 房间广播示例 }
# @Date: 2026/04/02
from fastapi import FastAPI, WebSocket, WebSocketDisconnect

from py_tools.connections.websocket import WebSocketHub

app = FastAPI()
hub = WebSocketHub()


@app.get("/")
async def index():
    return {
        "message": "fastapi websocket demo ready",
        "websocket": "/ws/{client_id}",
    }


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
                await websocket.send_json(
                    {
                        "event": "join_room_ack",
                        "room_id": room_id,
                        "data": {"client_id": client_id},
                    }
                )
                continue

            if event == "leave_room":
                await hub.leave_room(client_id, room_id)
                await websocket.send_json(
                    {
                        "event": "leave_room_ack",
                        "room_id": room_id,
                        "data": {"client_id": client_id},
                    }
                )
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

            if event == "broadcast":
                await hub.broadcast(
                    {
                        "event": "broadcast",
                        "data": {
                            "client_id": client_id,
                            "message": data.get("message"),
                        },
                    }
                )
                continue

            await websocket.send_json(
                {
                    "event": "error",
                    "data": {"message": f"unsupported event: {event}"},
                }
            )
    except WebSocketDisconnect:
        await hub.unregister(client_id)
