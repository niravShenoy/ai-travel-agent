from datetime import datetime
import json
import os
from typing import Dict, Any

from google.adk.agents.callback_context import CallbackContext
from google.adk.sessions.state import State
from google.adk.tools import ToolContext

from src.shared_libraries import constants

DEFAULT_STATE_PATH = os.getenv(
    "FLIGHT_STATE", "src/state/default_state.json"
)

def memorize(key: str, value: str, tool_context: ToolContext):
    memory_dict = tool_context.state
    memory_dict[key] = value
    print(f"Stored {key}: {value}")
    return {"status": f"Stored {key}: {value}"}

def _set_initial_states(source: Dict[str, Any], target: State | dict[str, Any]):
    """
    Setting the initial session state given a JSON object of states.

    Args:
        source: A JSON object of states.
        target: The session state object to insert into.
    """
    if constants.SYSTEM_TIME not in target:
        target[constants.SYSTEM_TIME] = str(datetime.now())

    if constants.FLIGHT_INITIALIZED not in target:
        target[constants.FLIGHT_INITIALIZED] = True

        target.update(source)

def _load_default_flight_state(callback_context: CallbackContext):
    data = {}
    with open(DEFAULT_STATE_PATH, "r") as file:
        data = json.load(file)
        print(f"\nLoading default flight state: {data}\n")

    _set_initial_states(data["state"], callback_context.state)