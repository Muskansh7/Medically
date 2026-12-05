
import asyncio

from fastapi import WebSocket, WebSocketDisconnect

from backend.app.limiter import check_rate_limit
from backend.app.schemas import ChatRequest
from graph.medical_graph import medical_graph


def get_identity(websocket: WebSocket):
    client = websocket.client
    return client.host if client else "unknown"


async def generate_answer(data: ChatRequest):
    state = {
        "query": data.query,
        "conversation_history": data.conversation_history,
        "image_path": data.image_path
    }

    result = await asyncio.to_thread(
        medical_graph.invoke,
        state
    )

    return {
        "answer": result.get("final_answer", ""),
        "sources": result.get("sources", []),
        "urgency_stage": result.get("urgency_stage"),
        "risk_level": result.get("risk_level")
    }


async def stream_text(websocket: WebSocket, answer: str):
    for i in range(0, len(answer), 12):
        await websocket.send_json({
            "type": "chunk",
            "content": answer[i:i + 12]
        })


async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    identity = get_identity(websocket)

    try:
        while True:
            raw = await websocket.receive_text()

            try:
                data = ChatRequest.model_validate_json(raw)
            except Exception:
                await websocket.send_json({
                    "type": "error",
                    "message": "Invalid request format."
                })
                continue

            try:
                allowed = await check_rate_limit(identity)
            except Exception:
                await websocket.send_json({
                    "type": "error",
                    "message": "Rate limiter unavailable."
                })
                continue

            if not allowed:
                await websocket.send_json({
                    "type": "error",
                    "message": "Rate limit exceeded. Try again later."
                })
                continue

            try:
                result = await generate_answer(data)

                await stream_text(
                    websocket,
                    result["answer"]
                )

                await websocket.send_json({
                    "type": "complete",
                    "sources": result["sources"],
                    "urgency_stage": result["urgency_stage"],
                    "risk_level": result["risk_level"]
                })

            except WebSocketDisconnect:
                raise

            except Exception:
                await websocket.send_json({
                    "type": "error",
                    "message": "Unable to process your request."
                })

    except WebSocketDisconnect:
        pass
