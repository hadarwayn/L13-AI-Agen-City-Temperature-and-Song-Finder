import os
import requests
from dotenv import load_dotenv

load_dotenv()

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
if not YOUTUBE_API_KEY:
    raise ValueError("YOUTUBE_API_KEY not found in .env file.")

YOUTUBE_SEARCH_URL = "https://www.googleapis.com/youtube/v3/search"
YOUTUBE_VIDEOS_URL = "https://www.googleapis.com/youtube/v3/videos"

def get_youtube_song(location: str):
    """
    Finds the most popular YouTube song that is ABOUT the specific city.
    Returns (video_url, video_title, view_count) or (None, None, None)
    """

    try:
        city = location.split(",")[0].strip()  # Extract just city name
        country = location.split(",")[1].strip() if "," in location else ""
        
        # Try multiple search strategies, in order of specificity
        search_queries = [
            f'"{city}" song official',  # Exact phrase match
            f"song about {city}",
            f"{city} {country} song",
            f"{city} official music video"
        ]
        
        region = extract_country_code(location)
        best_result = None
        
        for query in search_queries:
            print(f"🔍 Searching: {query}")
            
            # Search for videos
            search_params = {
                "part": "snippet",
                "q": query,
                "type": "video",
                "videoCategoryId": "10",  # Music category only
                "regionCode": region,
                "maxResults": 10,  # Get more results to filter better
                "key": YOUTUBE_API_KEY
            }

            search_response = requests.get(YOUTUBE_SEARCH_URL, params=search_params, timeout=10)
            if search_response.status_code != 200:
                print(f"⚠️ YouTube API error: {search_response.text}")
                continue

            search_data = search_response.json().get("items", [])
            if not search_data:
                continue

            # Collect video IDs
            video_ids = [item["id"]["videoId"] for item in search_data]

            # Fetch statistics and full details
            stats_params = {
                "part": "statistics,snippet",
                "id": ",".join(video_ids),
                "key": YOUTUBE_API_KEY
            }

            stats_response = requests.get(YOUTUBE_VIDEOS_URL, params=stats_params, timeout=10)
            stats_data = stats_response.json().get("items", [])

            if not stats_data:
                continue

            # Filter: title or description must mention the city name
            filtered = [
                v for v in stats_data
                if city.lower() in v["snippet"]["title"].lower() or 
                   city.lower() in v["snippet"]["description"].lower()
            ]
            
            if not filtered:
                print(f"  ❌ No results with '{city}' in title/description")
                continue

            # Sort by view count
            ranked = sorted(
                filtered,
                key=lambda v: int(v["statistics"].get("viewCount", 0)),
                reverse=True
            )

            if ranked:
                best_result = ranked[0]
                print(f"  ✅ Found relevant song!")
                break  # Stop searching once we find good results

        if not best_result:
            print(f"❌ No song found that is specifically about {city}")
            return None, None, None

        title = best_result["snippet"]["title"]
        views = int(best_result["statistics"].get("viewCount", 0))
        video_url = f"https://www.youtube.com/watch?v={best_result['id']}"

        print(f"🎵 Found top song: {title} ({views:,} views)")
        return video_url, title, views

    except Exception as e:
        print(f"🎧 YouTube request failed: {e}")
        return None, None, None


def extract_country_code(location: str) -> str:
    """
    Extracts ISO country code for YouTube region filtering.
    """
    country_map = {
        "Israel": "IL", "Germany": "DE", "France": "FR", "United States": "US",
        "USA": "US", "United Kingdom": "GB", "UK": "GB", "Japan": "JP",
        "Spain": "ES", "Italy": "IT", "Canada": "CA", "India": "IN",
        "Australia": "AU", "Brazil": "BR", "Mexico": "MX", "Netherlands": "NL",
        "Sweden": "SE", "Norway": "NO", "Denmark": "DK", "Finland": "FI"
    }

    country_part = location.split(",")[-1].strip().title()
    return country_map.get(country_part, "US")