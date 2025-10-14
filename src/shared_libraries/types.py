from typing import Optional, Union

from google.genai import types
from pydantic import BaseModel, Field

json_response_config = types.GenerateContentConfig(
    response_mime_type="application/json"
)


class Seat(BaseModel):
    is_available: bool = Field(description="If the flight seat available.")
    price_in_eur: int = Field(description="Price of selected seat")
    seat_number: str = Field(description="Seat number in flight")


class SeatsSelection(BaseModel):
    seats: list[list[Seat]]


class AirportDetails(BaseModel):
    city_name: str = Field(description="City name, e.g. Bangalore")
    airport_code: str = Field(description="IATA code for airport, e.g. BLR")
    timestamp: str = Field(description="Departure or Arrival date and time")


class Flight(BaseModel):
    flight_number: str = Field(description="Unique flight identifier, e.g. EK564")
    departure: AirportDetails
    airlines: list[str] = Field(description="Airline name, e.g. Emirates")
    price_in_eur: int = Field(description="Flight price in EUR")


class FlightSelection(BaseModel):
    flights: list[Flight]


class FlightDetails(BaseModel):
    departure_airport: str = Field(
        description="Departure airport IATA, e.g. LAX")
    arrival_airport: str = Field(description="Arrival airport IATA, e.g. JFK")
    flight_number: str = Field(description="Flight number, e.g. EK564")
    boarding_time: str = Field(description="Time in HH:MM format, e.g. 17:50")
    seat_number: str = Field(description="Seat Row and position, e.g. 11A")
    departure_time: str = Field(description="Time in HH:MM format, e.g. 21:30")
    arrival_time: str = Field(description="Time in HH:MM format, e.g. 01:20")
    price: Optional[str] = Field(description="Total fare")
    booking_id: Optional[str] = Field(
        description="Booking Reference ID, e.g. LMN-012-STU")
