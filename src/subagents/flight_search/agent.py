""" Flight selection agent to handle the selection phases of booking flight tickets. """

from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool
from google.genai.types import GenerateContentConfig

from src.subagents.flight_search import prompt
from src.shared_libraries import types
from src.tools.memory import memorize

MODEL="gemini-2.0-flash"


flight_search_agent = Agent(
            name="flight_search_agent",
            model=MODEL,
            description="""
                        Given departure airport, arrival airport and flight date, lists available flights matching the criteria.
                        """,
            instruction=prompt.FLIGHT_SEARCH_PROMPT,
            output_schema = types.FlightSelection,
            output_key="flight",
            generate_content_config=types.json_response_config,
        )

flight_seat_selection_agent = Agent(
            name="flight_seat_selection_agent",
            model=MODEL,
            description="""
                        Performs seat selection of flight based on the users inputs
                        """,
            instruction=prompt.FLIGHT_SEARCH_PROMPT,
            output_schema = types.SeatSelection,
            output_key="seat",
            generate_content_config=types.json_response_config,
        )

flight_selection_agent = Agent(
            name="flight_selection_agent",
            model=MODEL,
            description="""
                        Main agent that performs selection of flight and flight seats based on the users inputs
                        """,
            instruction=prompt.FLIGHT_SELECTION_PROMPT,
            tools=[
                AgentTool(agent=flight_search_agent),
                AgentTool(agent=flight_seat_selection_agent),
                memorize
            ],
            generate_content_config=GenerateContentConfig(
                temperature=0.0, 
                top_p=0.5
            )
        )