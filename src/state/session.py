from google.adk.sessions import InMemorySessionService

import logging

logger = logging.getLogger(__name__)

# Create the session, providing the initial state
async def initialize_stateless_session(app_name, user_id, session_id, session_service_stateful=None):
    if not session_service_stateful:
        session_service_stateful = InMemorySessionService()
    logger.info("New InMemorySessionService created for state demonstration.")

    SESSION_ID_STATEFUL = "session_state_demo_001"
    USER_ID_STATEFUL = "user_state_demo"

    initial_state = {
        "flight_date": "Today"
    }

    session_stateful = await session_service_stateful.create_session(
        app_name=app_name,
        user_id=user_id,
        session_id=session_id,
        state=initial_state 
    )

    logger.info(f"Session '{session_id}' created for user '{user_id}'.")

    # Verify the initial state was set correctly
    retrieved_session = await session_service_stateful.get_session(app_name=app_name,
                                                            user_id=user_id,
                                                            session_id = session_id)
    logger.info("\n--- Initial Session State ---")
    if retrieved_session:
        logger.info(retrieved_session.state)
        return {
            "status": "success",
        }
    else:
        logger.error("Error: Could not retrieve session.")
        return {
            "status": "error",
        }

    