import os
import httpx
from typing import List, Dict, Any

OFSTED_API_KEY = os.getenv("OFSTED_API_KEY")
OFSTED_FEED_API_ENDPOINT = os.getenv("OFSTED_FEED_API_ENDPOINT")

async def fetch_ofsted_data() -> List[Dict[str, Any]]:
    if not OFSTED_API_KEY or not OFSTED_FEED_API_ENDPOINT:
        return []

    headers = {
        "Authorization": f"Bearer {OFSTED_API_KEY}"
    }
    async with httpx.AsyncClient() as client:
        response = await client.get(OFSTED_FEED_API_ENDPOINT, headers=headers)
        if response.status_code == 200:
            return response.json()
    return []
