import os
import httpx
from typing import Optional, Tuple

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GOOGLE_GEOCODING_API_URL = "https://maps.googleapis.com/maps/api/geocode/json"

async def geocode_address(address: str) -> Optional[Tuple[float, float]]:
    if not GOOGLE_API_KEY:
        return None

    params = {
        "address": address,
        "key": GOOGLE_API_KEY,
    }
    async with httpx.AsyncClient() as client:
        response = await client.get(GOOGLE_GEOCODING_API_URL, params=params)
        if response.status_code == 200:
            data = response.json()
            if data["status"] == "OK" and data["results"]:
                location = data["results"][0]["geometry"]["location"]
                return location["lat"], location["lng"]
    return None
