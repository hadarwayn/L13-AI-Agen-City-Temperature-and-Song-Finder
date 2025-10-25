import os
import google.generativeai as genai
from src.tools import weather_tool, converter_tool, youtube_tool
from dotenv import load_dotenv

load_dotenv()

try:
    gemini_key = os.getenv("GEMINI_API_KEY")
    if not gemini_key:
        raise ValueError("GEMINI_API_KEY not found in .env file.")

    genai.configure(api_key=gemini_key)

except Exception as e:
    print(f"Failed to initialize Gemini client: {e}")
    print("Please make sure your GEMINI_API_KEY is set in the .env file.")
    exit()

# Enhanced prompt for multilingual support
CITY_COUNTRY_PROMPT = """You are an assistant that extracts *only* the city and country from user text.
Accept input in ANY language (English, Hebrew, Arabic, etc.).
If the text includes only a city, identify which country it most likely belongs to.
Return the result in English as: City, Country.

Examples:
'בת ים ישראל' → 'Bat Yam, Israel'
'מודיעין ישראל' → 'Modiin, Israel'
'ירושלים' → 'Jerusalem, Israel'
'Jerusalem' → 'Jerusalem, Israel'
'Berlin' → 'Berlin, Germany'

IMPORTANT: Always transliterate Hebrew/Arabic city names to their standard English spelling.
If unsure, return 'UNKNOWN'."""

model = genai.GenerativeModel(model_name="models/gemini-2.5-pro")

def normalize_location(user_input: str) -> str | None:
    """
    Uses Gemini to detect and normalize city + country names.
    Supports multilingual input including Hebrew.
    """
    try:
        # Clean the input to avoid encoding issues
        cleaned_input = user_input.encode('utf-8', errors='ignore').decode('utf-8')
        
        response = model.generate_content(CITY_COUNTRY_PROMPT + "\nUser: " + cleaned_input)
        location = response.text.strip()
        
        if location.lower() == "unknown" or not location:
            print("⚠️ Gemini couldn't identify the location. Using input as-is.")
            return user_input
            
        return location
        
    except Exception as e:
        print(f"Error contacting Gemini: {e}")
        print("⚠️ Falling back to direct input")
        return user_input


def run_agent(user_input: str) -> None:
    """
    AI Agent main workflow.
    Args:
        user_input: The city and country string (e.g., "Berlin, Germany")
    """
    location = normalize_location(user_input)
    if not location:
        print("❌ Sorry, I couldn't identify your city or country.")
        return

    print(f"✅ Location identified as: {location}")

    # (1) Get Weather
    temp_c = weather_tool.get_weather(location)
    if temp_c is None:
        print(f"🌧️ Sorry, I couldn't find the weather for {location}.")
        return

    # (2) Convert Temperature
    temp_f = converter_tool.convert_celsius_to_fahrenheit(temp_c)

    # (3) Get Song (ranked by popularity)
    song_link, song_title, song_views = youtube_tool.get_youtube_song(location)

    print("\n--- City Report ---")
    print(f"Location: {location}")
    print(f"Temperature: {temp_c}°C ({temp_f:.1f}°F)")
    if song_link:
        print(f"🎵 Top song: {song_title}")
        print(f"Views: {song_views:,}")
        print(f"Link: {song_link}")
    else:
        print("🎵 No song found for this location.")