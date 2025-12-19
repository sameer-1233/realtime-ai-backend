# Realtime AI Backend (WebSockets + Supabase)

## Overview
This project implements a high-performance asynchronous backend that simulates a
real-time conversational AI session. The backend focuses on real-time bi-directional
communication, session state management, persistence design using Supabase, and
post-session automation.

The goal of this project is to demonstrate core backend engineering patterns rather than
UI/UX or production deployment.

---

## Features
- Real-time bi-directional communication using WebSockets
- Asynchronous token-by-token response streaming
- Session-based state management across multiple user turns
- Conditional routing logic for complex interactions
- Supabase-aligned persistence design (session metadata + event logs)
- Post-session background processing and summary generation

---

## Tech Stack
- **FastAPI** – asynchronous Python backend framework  
- **Python asyncio** – non-blocking concurrency  
- **WebSockets** – real-time communication  
- **Supabase (Postgres)** – persistence layer design  

---

## WebSocket Endpoint

Each client connects using a unique `session_id`.  
User messages are received asynchronously and AI responses are streamed back to the client
token-by-token to simulate a low-latency conversational experience.

---

## Realtime Session & Streaming
- The backend listens for WebSocket connections.
- User input is processed asynchronously.
- AI responses are streamed incrementally rather than sent as a single response.
- This mirrors real-world LLM streaming behavior.

---

## Complex Interaction Handling
The backend implements conditional routing logic that dynamically changes the system
behavior based on user input. For example:
- Requests containing the word *“summary”* trigger a summarization-focused workflow.
- Other inputs follow a general conversational workflow.

This demonstrates multi-step routing and interaction beyond simple question-answering.

---

## State Management
- Each WebSocket session is uniquely identified by `session_id`.
- Conversation state is preserved across multiple user turns.
- All messages and AI response tokens are tracked per session.

---

## Persistence (Supabase)
The backend is designed to persist data using Supabase Postgres with two tables:

### `sessions`
Stores high-level session metadata:
- session_id
- user_id
- start_time
- end_time
- summary
- duration_seconds

### `session_events`
Stores a detailed chronological log of session events:
- user messages
- AI response tokens
- system events

The complete SQL schema is provided in:

### Note on Execution Environment
Due to Google Colab limitations with async event loops and database drivers, an in-memory
store is used during notebook execution. The backend architecture and persistence design
are production-aligned, and the full Supabase SQL schema is provided separately.

---

## Post-Session Processing
When a WebSocket connection closes:
1. The backend detects the disconnect event.
2. An asynchronous background task is triggered.
3. The conversation history is analyzed.
4. A concise session summary is generated.
5. The session end time and duration are finalized.

This demonstrates post-session automation and background processing.

---

## Running the Server
```bash
uvicorn app:app --host 0.0.0.0 --port 8000
