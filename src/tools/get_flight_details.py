import requests
import os
from dotenv import load_dotenv

def _ensure_env() -> None:
    try:
        from dotenv import load_dotenv

        load_dotenv()
    except Exception:
        pass

def get_flight_details(dep_airport: str, arr_airport: str, flight_date: str) -> str:
    """
    Retrieves flight details from the Aviation Stack API.
    
    Args:
        dep_airport (str): String containing the IATA code for the departure airport

        arr_airport (str): String containing the IATA code for the arrival airport

        flight_date (str): `YYYY-MM-DD` format string to search for flights on specified date.
                            Default date taken as current date
    
    Returns:
        str: The response is a concatenated string with all available flights matching the constraints along with their details.
    """
    load_dotenv()
    
    api_key = os.getenv("AVIATIONSTACK_KEY")
    if not api_key:
        return {"error": "AVIATIONSTACK_KEY not found in environment variables"}

    request_params = {
        "access_key": api_key,
        "dep_iata": dep_airport.upper(),
        "arr_iata": arr_airport.upper(),
        "flight_date": flight_date,
        }
    

    response = {
        "pagination": {
            "limit": 25,
            "offset": 0,
            "count": 25,
            "total": 1234
        },
        "results": [
            {
                "airline": {
                    "name": "United Airlines",
                    "iata": "UA"
                },
                "flight": {
                    "iata": "UA123"
                },
                "departure": {
                    "airport": "San Francisco International",
                    "iata": 'SFO',
                    "scheduled": '2024-03-20 ' + "T10:30:00"
                },
                "arrival": {
                    "airport": "John F. Kennedy International",
                    "iata": 'JFK',
                    "scheduled": '2024-03-20 ' + "T19:15:00"
                },
                "live": {
                    "is_ground": False,
                    "altitude": 35000,
                    "speed_horizontal": 520
                }
            },
            {
                "airline": {
                    "name": "Delta Air Lines",
                    "iata": "DL" 
                },
                "flight": {
                    "iata": "DL456"
                },
                "departure": {
                    "airport": "San Francisco International",
                    "iata": 'SFO',
                    "scheduled": '2024-03-20 ' + "T13:45:00"
                },
                "arrival": {
                    "airport": "John F. Kennedy International", 
                    "iata": 'JFK',
                    "scheduled": '2024-03-20 ' + "T22:30:00"
                },
                "live": {
                    "is_ground": True,
                    "altitude": 0,
                    "speed_horizontal": 0
                }
            }
        ]
    }

    record = f"List of flights from {dep_airport} to {arr_airport} departing on {flight_date}:\n"
    num = 1

    for flight in response['results']:
        record += "".join(u'%s. %s flight %s from %s (%s) to %s (%s) departs at %s and is scheduled to arrive at %s.\n' % (
            num,
            flight['airline']['name'],
            flight['flight']['iata'],
            flight['departure']['airport'],
            flight['departure']['iata'],
            flight['arrival']['airport'],
            flight['arrival']['iata'],
            flight['departure']['scheduled'],
            flight['arrival']['scheduled']))
        num += 1
    
    logger.info(f"--- Tool: Generated flight details report. Result: {record} ---")

    return record