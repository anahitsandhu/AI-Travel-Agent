import os
from typing import Optional

from serpapi import GoogleSearch
from pydantic import BaseModel, Field
from langchain_core.tools import tool

from langchain_core.tools import tool

class HotelsInput(BaseModel):
    q: str = Field(description="Location of the hotel")
    check_in_date: str = Field(description="Check-in date. Format: YYYY-MM-DD")
    check_out_date: str = Field(description="Check-out date. Format: YYYY-MM-DD")
    sort_by: Optional[str] = Field("8", description="Sort results. Default: highest rating")
    adults: Optional[int] = Field(1, description="Number of adults")
    children: Optional[int] = Field(0, description="Number of children")
    rooms: Optional[int] = Field(1, description="Number of rooms")
    hotel_class: Optional[str] = Field(None, description="Filter by hotel class (2,3,4,5)")



@tool(args_schema=HotelsInput)
def hotels_finder(
    q: str,
    check_in_date: str,
    check_out_date: str,
    sort_by: Optional[str] = "8",
    adults: Optional[int] = 1,
    children: Optional[int] = 0,
    rooms: Optional[int] = 1,
    hotel_class: Optional[str] = None,
):
    """
    Find hotels using the Google Hotels engine.
    """
    query_params = {
        "api_key": os.environ.get("SERPAPI_API_KEY"),
        "engine": "google_hotels",
        "hl": "en",
        "gl": "us",
        "q": q,
        "check_in_date": check_in_date,
        "check_out_date": check_out_date,
        "currency": "USD",
        "adults": adults,
        "children": children,
        "rooms": rooms,
        "sort_by": sort_by,
        "hotel_class": hotel_class,
    }

    try:
        search = GoogleSearch(query_params)
        results = search.get_dict()
    except Exception as e:
        return {"error": str(e)}

    # Return only top 5 hotels
    return results.get("properties", [])[:5]

    if not top_hotels:
        return "No hotels found."

    output = ""
    for i, hotel in enumerate(top_hotels, 1):
        name = hotel.get("title", "Unknown")
        price = hotel.get("price", {}).get("raw", "N/A")
        rating = hotel.get("rating", "N/A")
        output += f"{i}. {name} | Price: {price} | Rating: {rating}\n"

    return output

