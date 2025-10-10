# AI Travel Agent

Project managed with uv.

## Overview

This project is a multi-agent conversational AI system for an airline. It uses a team of agents built with Google's Agent Development Kit (ADK) to collaborate and accomplish end-to-end travel tasks. The system can:

- Search live flight schedules
- Book flights
- Monitor live flight status
- Manage bookings

Agents coordinate via a root agent to plan, route, and use tools or services, providing accurate and concise responses to users.

## Setup

1. Create venv: uv venv
2. Activate: .\.venv\Scripts\Activate.ps1 (PowerShell)
3. Sync deps: uv sync

If uv is not installed, install it first:

```bash
pip install uv
```

## Dependencies

- crewai
- langchain
- langchain-huggingface
- requests
- python-dotenv
- fastapi
- google-adk
- google-genai
- asyncio
- mlflow
- uvicorn
- streamlit

## Project Structure

High-level layout (excluding the `notebooks` directory):

```
.
├─ api/                  # Backend/API services (e.g., FastAPI endpoints)
├─ src/
│  ├─ agents/
│  │  ├─ agent.py       # Root agent factory using Google's ADK
│  │  └─ subagents/     # Specialized sub-agents (routing, booking, status, etc.)
│  └─ tools/            # Tool implementations used by agents
├─ ui/                   # Frontend or app UI (e.g., Streamlit)              # MLflow runs and artifacts
├─ docker-compose.yml
├─ Dockerfile
├─ pyproject.toml        # Project metadata and dependencies
└─ uv.lock               # uv lockfile
```
