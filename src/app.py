"""Simple terminal chat with Google ADK root agent.

Run with: uv run python -m src.app
"""

from __future__ import annotations

import asyncio
from typing import Any
from dotenv import load_dotenv
import os

from src.agents.root_agent import get_default_root_agent
from src.agents.subagents.flight_search_agent import get_flight_details_agent
from src.state.session import initialize_stateless_session
from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from google.genai import types
import logging

# Load environment variables from .env file
load_dotenv()

logger = logging.getLogger(__name__)

async def call_agent_async(user_query: str, runner, user_id, session_id):
    """
    Asynchronously calls the agent with the given user query and returns the final response.

    Args:
        user_query (str): The user's query string.
        runner: The ADK Runner instance.
    """
    logger.info(f"Calling agent with query: {user_query}")
    content = types.Content(role="user", parts=[types.Part(text=user_query)])
    
    final_response_text = "Agent did not return a response."

    async for event in runner.run_async(user_id=user_id, session_id=session_id, new_message=content):
        if event.is_final_response():
            if event.content and event.content.parts:
                response_parts = []
                for part in event.content.parts:
                    if hasattr(part, 'text') and part.text:
                        response_parts.append(part.text)
                    # elif hasattr(part, 'function_call') and part.function_call:
                    #     response_parts.append(f"[Function call: {part.function_call.name}]")
                
                if response_parts:
                    final_response_text = response_parts
                else:
                    final_response_text = "Agent returned empty response."
            elif event.actions and event.actions.escalate:
                final_response_text = f"Agent escalated: {event.error_message or 'Unknown error'}"
                break
    logger.info(f"Agent final response: {final_response_text}")
    return final_response_text


async def main() -> None:
    """Main chat loop."""
    # Configure logging to see more details
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    APP_NAME = "flight_booking_app"
    USER_ID = "user_1"
    SESSION_ID = "session_001"

    root_agent = get_default_root_agent()

    session_service_stateful = InMemorySessionService()

    session_response = await initialize_stateless_session(app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID, session_service_stateful=session_service_stateful)
    if session_response["status"] == "error":
        logger.error("Error creating session.")
        exit

    runner = Runner(
        agent=root_agent,
        app_name=APP_NAME,
        session_service=session_service_stateful
    )

    logger.info("AI Travel Agent (type 'exit' to quit)")
    while True:
        try:
            user_text = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            logger.info("\nGoodbye!")
            break

        if not user_text:
            continue
        if user_text.lower() in {"exit", "quit", "q"}:
            logger.info("Goodbye!")
            break

        try:
            reply = await call_agent_async(
                user_query=user_text,
                runner=runner,
                user_id=USER_ID,
                session_id=SESSION_ID
            )
        except Exception as e:
            reply = f"Sorry, I ran into an error: {e}"

        logger.info(f"Agent: {reply}")
        user_text = ""


if __name__ == "__main__":
    asyncio.run(main())


