# PRD – AI Agent Project: City Temperature and Song Finder

## 1. Executive Summary
The goal of this project is to build a modular **AI Agent** that interacts with the user through a command-line interface (CLI).  
The user enters the name of a city and country (in any language, including Hebrew).  
The AI Agent uses **Google Gemini** to normalize the input into English, retrieves real-time weather data using **Tomorrow.io** (via geocoding), converts the temperature to Fahrenheit, and finally uses **YouTube Data API** to find the most popular song **specifically about** that city.

---

## 2. Objectives & Success Criteria

**Objectives:**
- Create a modular AI system composed of four tools ("functions" or "agents").
- Integrate external APIs (Gemini, Tomorrow.io, YouTube Data API, Open-Meteo Geocoding).
- Maintain strong code readability, security, and modularity.
- Demonstrate real AI-driven decision-making (city and country inference, multilingual support).
- Provide accurate, localized results (songs and weather from the correct country).

**Success Criteria:**
- Runs simply with `python main.py`
- Supports multilingual input (English, Hebrew, etc.)
- Automatically normalizes city and country names to English.
- Uses geocoding to convert locations to coordinates for accurate weather data.
- Shows Celsius and Fahrenheit temperatures from Tomorrow.io.
- Finds a **popular, relevant YouTube song specifically about that city**, ranked by view count.
- Filters YouTube results to ensure songs are actually about the city (not just from that region).
- All API keys are stored securely in `.env` and excluded via `.gitignore`.
- Code runs in WSL Linux, inside a `uv` virtual environment.

---

## 3. Target Users & Use Cases

| User Type | Purpose |
|------------|----------|
| Travelers | Quickly check temperature & cultural music of any city |
| Students | Learn how AI integrates with APIs |
| Developers | Example of multi-agent, API-based AI architecture |
| Hobbyists | Discover popular songs from any city and region |

All coordinated by the central AI agent.

---

## 4. Functional Requirements

### 4.1. Agent (main.py + agent.py)
- The agent is started with `python main.py`.
- The program asks:
  1. City name (can be in any language, e.g., בת ים or Paris)
  2. Country name (e.g., ישראל, France, USA)
- The agent combines both into a full location, e.g., "Bat Yam, Israel".
- **Gemini** converts non-English input into a standardized English form for accurate API queries.
- The system then:
  1. **Geocodes** the location (converts "City, Country" to latitude/longitude coordinates)
  2. Fetches temperature from **Tomorrow.io** using coordinates
  3. Converts temperature to Fahrenheit
  4. Searches **YouTube** for songs specifically about that city (filters by title/description relevance)

### 4.2. AI Logic & API Integrations

#### 4.2.1. Gemini (Language Normalization)
- Accepts multilingual input (Hebrew, Arabic, English, etc.)
- Normalizes city and country names to standard English format
- Handles encoding issues with non-Latin scripts
- Falls back to direct input if normalization fails

#### 4.2.2. Geocoding (Open-Meteo API)
- Converts "City, Country" to precise latitude/longitude coordinates
- Free API, no key required
- Eliminates ambiguity for cities with same names in different countries
- Ensures accurate weather data retrieval

#### 4.2.3. Weather (Tomorrow.io API)
- Uses geocoded coordinates for precise location
- Returns real-time temperature in Celsius
- Handles API errors gracefully

#### 4.2.4. YouTube Search (YouTube Data API v3)
- Uses multiple search strategies (exact phrase, "about city", official)
- Filters to **Music category only** (videoCategoryId: 10)
- Validates that city name appears in video title OR description
- Ranks results by view count
- Returns most popular song **specifically about** the city

---

## 5. Technical & Non-Functional Requirements

| Area          | Requirement                                            |
| ------------- | ------------------------------------------------------ |
| Language      | Python 3.12+                                           |
| Environment   | Linux (WSL 2) with `uv` virtual environment            |
| APIs          | Gemini, Tomorrow.io, YouTube Data API v3, Open-Meteo Geocoding |
| Rate Limiting | Graceful handling of 429/403 errors                    |
| Performance   | Real-time response under 15 seconds                    |
| Security      | No API keys in code or GitHub                          |
| Code Quality  | PEP8 compliance, type hints, error handling            |
| Modularity    | Each tool ≤ 200 lines; single-responsibility functions |
| Multilingual  | Support for Hebrew, English, and other languages       |

---

## 6. System Architecture

```
User Input (Any Language)
   ↓
main.py  →  agent.py (Gemini normalization)
   ↓
+-----------------------+
| Tools Package (src/tools) |
|   ├─ weather_tool.py       →  Open-Meteo Geocoding + Tomorrow.io API
|   ├─ converter_tool.py     →  °C→°F conversion
|   └─ youtube_tool.py       →  YouTube Data API search + filtering
+-----------------------+
   ↓
Formatted Output (City, Country, Temperature, Song Link)
```

---

## 7. API Setup Instructions

| API                     | Description                                | Env Variable       | Cost |
| ----------------------- | ------------------------------------------ | ------------------ | ---- |
| **Google Gemini**       | Language normalization & country detection | `GEMINI_API_KEY`   | Free tier available |
| **Tomorrow.io**         | Real-time temperature data                 | `TOMORROW_API_KEY` | Free tier available |
| **YouTube Data API v3** | Song search + ranking                      | `YOUTUBE_API_KEY`  | Free tier available |
| **Open-Meteo Geocoding**| Location to coordinates conversion         | None (free, no key)| Free |

Add API keys to `.env` (never push to GitHub):
```
GEMINI_API_KEY=your_key_here
TOMORROW_API_KEY=your_key_here
YOUTUBE_API_KEY=your_key_here
```

---

## 8. Learning Demonstration

| Experiment        | Input                     | Expected Result                                  |
| ----------------- | ------------------------- | ------------------------------------------------ |
| Hebrew City Input | "בת ים, ישראל"            | Detects "Bat Yam, Israel" and fetches local data |
| Hebrew Normalization | "מודיעין, ישראל"       | Normalized to "Modiin, Israel"                   |
| Ambiguous City    | "Paris, France"           | Geocodes to correct coordinates                  |
| Famous Song       | "New York, USA"           | Finds "New York, New York" by Frank Sinatra      |
| Song Filtering    | Any city                  | Only returns songs actually about that city      |
| No Song Available | "Small Town, Country"     | Returns "No song found" message                  |

---

## 9. Success Evaluation

* **Accuracy:** ≥90% correct city-country detection and normalization.
* **Reliability:** No crashes, even for invalid or multilingual input.
* **Relevance:** YouTube results must be songs specifically about the city.
* **Clarity:** Printed output easy to understand.
* **Educational Value:** Demonstrates API orchestration with AI.
* **Security:** All API keys properly secured in `.env` file.

---

## 10. Known Limitations

1. **Terminal Display:** Hebrew text may display left-to-right during input in standard WSL terminal (use Windows Terminal for proper BiDi support).
2. **Song Availability:** Some small cities may not have famous songs about them.
3. **API Rate Limits:** Free tier APIs have daily request limits.
4. **Geocoding Accuracy:** Very small towns may not be in the geocoding database.

---

## 11. Future Enhancements (Optional)

- Add weather forecast (not just current temperature)
- Support for multiple songs (top 3 results)
- Save search history to file
- Web interface (Flask/FastAPI)
- Support for more languages
- Spotify integration as alternative to YouTube

---

**Version:** 2.0  
**Last Updated:** October 2025  
**Author:** Hadar Wayn