import pytest
from unittest.mock import AsyncMock, patch
from app.services.geocoder import geocode_address

@pytest.mark.asyncio
@patch("app.services.geocoder.httpx.AsyncClient")
async def test_geocode_address_success(mock_client):
    mock_response = AsyncMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "status": "OK",
        "results": [
            {
                "geometry": {
                    "location": {
                        "lat": 51.5074,
                        "lng": -0.1278
                    }
                }
            }
        ]
    }
    mock_client.return_value.__aenter__.return_value.get.return_value = mock_response

    address = "London, UK"
    coordinates = await geocode_address(address)
    assert coordinates == (51.5074, -0.1278)

@pytest.mark.asyncio
@patch("app.services.geocoder.httpx.AsyncClient")
async def test_geocode_address_failure(mock_client):
    mock_response = AsyncMock()
    mock_response.status_code = 400
    mock_client.return_value.__aenter__.return_value.get.return_value = mock_response

    address = "Invalid Address"
    coordinates = await geocode_address(address)
    assert coordinates is None
