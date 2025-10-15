"""
Root agent for the AI Travel Agent app.
"""

from google.adk.agents import Agent

from src import prompt

from src.subagents.flight_search.agent import flight_selection_agent
from src.subagents.flight_booking.agent import flight_booking_agent

from src.tools.memory import _load_default_flight_state, memorize


root_agent = Agent(
            name="root_agent",
            model="gemini-2.0-flash",
            description="""
                        Top-level coordinator for AI Travel Agent. 
                        Handles user goals and delegates to tools or sub-agents as needed.
                        """,
            instruction=prompt.ROOT_AGENT_PROMPT,
            sub_agents=[
                flight_selection_agent,
                flight_booking_agent,
            ],
            tools=[
                memorize,
            ],
            before_agent_callback = _load_default_flight_state
        )

