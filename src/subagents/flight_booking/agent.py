""" Flight booking agent to handle the booking phases of flight tickets after flight and seat selection. """

from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool
from google.genai.types import GenerateContentConfig

from src.subagents.flight_booking import prompt
from src.shared_libraries import types
from src.tools.memory import memorize

MODEL="gemini-2.0-flash"


payment_choice = Agent(
            name="payment_choice",
            model=MODEL,
            description="""
                        Show all available modes of payment to the user
                        """,
            instruction=prompt.PAYMENT_CHOICE_PROMPT,
            generate_content_config=types.json_response_config,
        )

process_payment = Agent(
            name="process_payment",
            model=MODEL,
            description="""
                        Performs payment based on users payment choice
                        """,
            instruction=prompt.PROCESS_PAYMENT_PROMPT,
            generate_content_config=types.json_response_config,
        )

flight_booking_agent = Agent(
            name="flight_booking_agent",
            model=MODEL,
            description="""
                        Main agent that performs booking of flight based on flight and seat selection
                        """,
            instruction=prompt.FLIGHT_BOOKING_PROMPT,
            tools=[
                AgentTool(agent=payment_choice),
                AgentTool(agent=process_payment),
                memorize
            ],
            generate_content_config=GenerateContentConfig(
                temperature=0.0, 
                top_p=0.5
            )
        )