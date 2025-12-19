import asyncio
import uuid
from datetime import datetime
from fastapi import FastAPI, WebSocket, WebSocketDisconnect

app = FastAPI(title="Realtime AI Backend")

# In-memory store (maps to Supabase tables conceptually)
sessions = {}
session_events = {}

# Simulated LLM streaming
async def stream_llm_response(user_message: str, system_prompt: str):
    response = (
        "This backend demonstrates real-time AI streaming using WebSockets, "
        "async processing, and session-based state management."
    )
    for token in response:
        await asyncio.sleep(0.03)
        yield token

# Post-session automation
async def process_session_summary(session_id: str):
    events = session_events.get(session_id, [])
    summary = f"Session contained {len(events)} logged events."

    sessions[session_id]["summary"] = summary
    sessions[session_id]["end_time"] = datetime.utcnow().isoformat()
    sessions[session_id]["duration_seconds"] = (
        datetime.fromisoformat(sessions[session_id]["end_time"])
        - datetime.fromisoformat(sessions[session_id]["start_time"])
    ).seconds

@app.websocket("/ws/session/{session_id}")
async def websocket_session(ws: WebSocket, session_id: str):
    await ws.accept()

    sessions[session_id] = {
        "user_id": "anonymous",
        "start_time": datetime.utcnow().isoformat(),
        "end_time": None,
        "summary": None,
    }
    session_events[session_id] = []

    try:
        while True:
            user_message = await ws.receive_text()
            session_events[session_id].append(user_message)

            if "summary" in user_message.lower():
                system_prompt = "You are an expert summarization assistant."
            else:
                system_prompt = "You are a helpful real-time AI assistant."

            async for token in stream_llm_response(user_message, system_prompt):
                await ws.send_text(token)
                session_events[session_id].append(token)

    except WebSocketDisconnect:
        asyncio.create_task(process_session_summary(session_id))
