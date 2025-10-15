## AI Travel Agent

End-to-end flight booking experience powered by a multi-agent system built on Google ADK. A hierarchical agent structure with a root agent that orchestrates the workflow while specialized subagents handle distinct parts of the journey:

- Flight and seat selection
- Booking confirmation and payment

The agents collaborate to keep context across steps, call tools when needed, and deliver a smooth conversational booking flow.

## Architecture and Agents

<img width="826" height="351" alt="image" src="https://github.com/user-attachments/assets/ce96bd61-0610-4737-b0a6-43ef2d36b0f0" />

- Root Orchestrator Agent (`src/agent.py`)
  - Coordinates the entire booking journey end-to-end
  - Maintains user context and routes tasks to the appropriate subagent

- Flight Search & Seat Selection Agent (`src/subagents/flight_search/agent.py`)
  - Gathers flight preferences (origin, destination, dates, seats)
  - Helps the user compare options and select flights and seats

- Booking Confirmation & Payment Agent (`src/subagents/flight_booking/agent.py`)
  - Confirms traveler details and selected itinerary
  - Handles booking confirmation steps and payment flow
  - Finalizes the reservation and provides the itinerary

Shared components:

- Prompts per agent in `src/prompt.py` and subagent prompt files
- Conversation context variables and state in `src/tools/memory.py` defined by `src/state/default_state.json`
- Common types/constants in `src/shared_libraries/`

## Prerequisites

- Python >= 3.12
- uv (Python package manager)
- Google ADK (Agent Development Kit)

Install uv if needed:

```bash
pip install uv
```

Install Google ADK if needed:

```bash
pip install google-adk
```

## Setup and Installation (using uv)

1) Clone the repository

```bash
git clone https://github.com/niravShenoy/ai-travel-agent.git
cd ai-travel-agent
```

2) Create a virtual environment with uv

```bash
uv venv
```

3) Activate the environment

PowerShell (Windows):

```bash
.\.venv\Scripts\Activate
```

bash (macOS/Linux):

```bash
source .venv/bin/activate
```

4) Sync and install dependencies

```bash
uv sync
```

This will install the dependencies from `pyproject.toml`, including:

- google-adk, google-genai
- fastapi, uvicorn
- requests, python-dotenv, asyncio, pydantic

## Running with Google ADK

From the project root, you can launch the agent using ADK:

```bash
adk run src
```

Or run the web interface:

```bash
adk web
```

Both commands will use the agents and tools defined under `src/`.

## Folder Structure

```
ai-travel-agent/
├─ docker-compose.yml
├─ Dockerfile
├─ pyproject.toml
├─ uv.lock
├─ README.md
└─ src/
   ├─ __init__.py
   ├─ agent.py                         # Root orchestrator agent (ADK)
   ├─ prompt.py                        
   ├─ shared_libraries/
   │  ├─ __init__.py
   │  ├─ constants.py                  # Project-wide constants
   │  └─ types.py                      # Shared types and dataclasses
   ├─ state/
   │  └─ default_state.json            # Default conversation/session state
   ├─ subagents/
   │  ├─ flight_search/
   │  │  ├─ __init__.py
   │  │  ├─ agent.py                   # Flight & seat selection
   │  │  └─ prompt.py
   │  └─ flight_booking/
   │     ├─ __init__.py
   │     ├─ agent.py                   # Confirmation & payment
   │     └─ prompt.py
   └─ tools/
      ├─ get_flight_details.py         # Tool to fetch flight options/details
      └─ memory.py                     # Conversation memory utilities
```
