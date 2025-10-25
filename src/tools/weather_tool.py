import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOMORROW_API_KEY = os.getenv("TOMORROW_API_KEY")
if not TOMORROW_API_KEY:
    raise ValueError("TOMORROW_API_KEY not found in .env file.")

BASE_URL = "https://api.tomorrow.io/v4/weather/realtime"
GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"

def geocode_location(location: str) -> tuple[float, float] | None:
    """
    Convert city name to latitude/longitude coordinates.
    Returns (lat, lon) or None if failed.
    """
    try:
        params = {
            "name": location,
            "count": 1,
            "language": "en",
            "format": "json"
        }
        response = requests.get(GEOCODE_URL, params=params, timeout=10)
        
        if response.status_code != 200:
            return None
            
        data = response.json()
        if not data.get("results"):
            return None
            
        result = data["results"][0]
        return result["latitude"], result["longitude"]
        
    except Exception as e:
        print(f"Geocoding failed: {e}")
        return None


def get_weather(location: str) -> float | None:
    """
    Gets the current temperature in Celsius for a given city and country.
    Example: location = 'Berlin, Germany' or 'Bat Yam, Israel'
    Returns temperature in Celsius, or None if failed.
    """
    try:
        # First, geocode the location
        coords = geocode_location(location)
        if not coords:
            print(f"⚠️ Could not find coordinates for {location}")
            return None
        
        lat, lon = coords
        print(f"📍 Coordinates: {lat}, {lon}")
        
        # Now fetch weather using coordinates
        params = {
            "location": f"{lat},{lon}",
            "apikey": TOMORROW_API_KEY,
            "units": "metric"
        }
        response = requests.get(BASE_URL, params=params, timeout=10)

        if response.status_code != 200:
            print(f"⚠️ Weather API error ({response.status_code}): {response.text}")
            return None

        data = response.json()
        temp_c = data["data"]["values"]["temperature"]
        return temp_c

    except requests.exceptions.RequestException as e:
        print(f"🌧️ Weather request failed: {e}")
        return None
    except KeyError:
        print("⚠️ Unexpected response format from Tomorrow.io")
        return None