# AI Agent: City Temperature and Song Finder

[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 1. Project Abstract

A command-line AI assistant that understands any city name **in any language** (including Hebrew), automatically normalizes it to English, retrieves live weather data using precise geocoding, converts it to Fahrenheit, and finds the **most popular YouTube song specifically about that city** – ranked by view count and filtered for relevance.

---

## 2. Applications & Use Cases

- **🌍 Travel Companion:** Quickly check temperature & discover cultural music of any city worldwide
- **📚 Educational Tool:** Demonstrates AI integration with multiple real APIs (Gemini, Tomorrow.io, YouTube)
- **👨‍💻 Developer Reference:** Shows secure, modular, multi-agent architecture with error handling
- **🎵 Music Discovery:** Find famous songs about cities you're interested in

---

## 3. Key Features

✅ **Multilingual Input:** Type city names in Hebrew, English, or any language  
✅ **Smart Normalization:** Gemini AI translates and standardizes all inputs to English  
✅ **Precise Geocoding:** Converts locations to coordinates for accurate weather data  
✅ **Live Weather:** Real-time temperature from Tomorrow.io (°C and °F)  
✅ **Relevant Songs:** YouTube results filtered to songs actually **about** the city (not just from that region)  
✅ **View Count Ranking:** Shows the most popular song based on YouTube views  
✅ **Secure Keys:** All API keys safely stored in `.env` file  
✅ **WSL Linux Ready:** 100% reproducible environment with `uv`

---

## 4. Environment Requirements

- **Python:** 3.12+
- **Operating System:** WSL 2 (Linux on Windows)
- **Virtual Environment:** `uv` package manager
- **APIs:**
  - Google Gemini (language normalization)
  - Tomorrow.io (weather data)
  - YouTube Data API v3 (song search)
  - Open-Meteo Geocoding (free, no key required)

---

## 5. Installation Instructions

Follow these steps exactly to set up the project on your computer.

### Step 1: Clone the Repository
```bash
git clone https://github.com/hadarwayn/L13-AI-Agent-City-Temperature-and-Song-Finder.git
cd L13-AI-Agent-City-Temperature-and-Song-Finder
```

### Step 2: Create Virtual Environment
We use `uv` to create a safe, isolated space for this project.
```bash
uv venv
```
(This creates a hidden folder named `.venv`)

### Step 3: Activate the Environment
You must do this **every time** you work on the project.
```bash
source .venv/bin/activate
```
(Your terminal prompt should now show `(.venv)`)

### Step 4: Install All Dependencies
`uv` will read the `requirements.txt` file and install everything.
```bash
uv pip install -r requirements.txt
```

### Step 5: Set Up Your API Keys (CRITICAL)

This project needs 3 API keys.

1. **Create the `.env` file:**
   ```bash
   nano .env
   ```

2. **Copy and paste this template:**
   ```
   GEMINI_API_KEY=your_gemini_key_here
   TOMORROW_API_KEY=your_tomorrow_key_here
   YOUTUBE_API_KEY=your_youtube_key_here
   ```

3. **Get your API keys:**
   - **Gemini:** https://aistudio.google.com/app/apikey
   - **Tomorrow.io:** https://www.tomorrow.io/weather-api/
   - **YouTube:** https://console.cloud.google.com/ (Enable YouTube Data API v3)

4. **Save and exit:**
   - Press `Ctrl+O`, then `Enter` (to save)
   - Press `Ctrl+X` (to exit)

---

## 6. How to Run

Once your `.env` and virtual environment are ready:

```bash
# Make sure you're in the project directory and virtual environment is activated
source .venv/bin/activate

# Run the program
python main.py
```

### Example Usage:

```
🌤️  Welcome to the City Temperature & Song Finder!
---------------------------------------------------
Enter the name of the city (e.g., Berlin, Paris, בת ים): Berlin
Enter the country or state (e.g., Germany, Israel, USA): Germany

Processing your request for: 'Berlin, Germany'

✅ Location identified as: Berlin, Germany
📍 Coordinates: 52.52437, 13.41053
🎵 Found top song: AK Ausserkontrolle - Berlin (7,445,764 views)

--- City Report ---
Location: Berlin, Germany
Temperature: 11.1°C (52.0°F)
🎵 Top song: AK Ausserkontrolle - Berlin (prod. Sonus030 & Dexer030)
Views: 7,445,764
Link: https://www.youtube.com/watch?v=PWdQj4QPFtY
```

---

## 7. Software Design

### 7.1 Architecture

```
main.py  (Entry Point)
   ↓
agent.py  (Gemini AI Coordinator)
   ↓
+--------------------------------+
|   Tools Package (src/tools)    |
|--------------------------------|
| weather_tool.py                |
|   ├─ geocode_location()        |
|   └─ get_weather()             |
|                                |
| converter_tool.py              |
|   └─ convert_celsius_to_f()    |
|                                |
| youtube_tool.py                |
|   ├─ get_youtube_song()        |
|   └─ extract_country_code()    |
+--------------------------------+
```

### 7.2 Component Descriptions

#### **main.py** (Entry Point)
- Handles user interaction and input collection
- Collects city and country from user
- Validates input is not empty
- Passes formatted location string to agent

#### **agent.py** (AI Coordinator)
- Uses Gemini AI to normalize multilingual input to English
- Handles encoding issues with non-Latin scripts (Hebrew, Arabic, etc.)
- Orchestrates the workflow between all three tools
- Formats and displays the final report

#### **weather_tool.py** (Weather Data)
- **geocode_location():** Converts "City, Country" to latitude/longitude using free Open-Meteo API
- **get_weather():** Fetches current temperature in Celsius from Tomorrow.io using coordinates
- Error handling for API failures and missing data

#### **converter_tool.py** (Temperature Conversion)
- Simple, reliable Celsius to Fahrenheit conversion
- Formula: `F = (C × 9/5) + 32`
- Type validation and error handling

#### **youtube_tool.py** (Song Search)
- Multiple search strategies (exact phrase, "about city", official videos)
- Filters results to **Music category only** (videoCategoryId: 10)
- Validates city name appears in video **title OR description**
- Ranks by view count and returns most popular relevant song
- Region-aware search using ISO country codes

### 7.3 Security Design
- All API keys stored in `.env` file (never committed to GitHub)
- `.gitignore` prevents accidental key exposure
- Environment variables loaded at runtime via `python-dotenv`

### 7.4 Data Flow
1. **Input:** User text (any language) → Gemini normalization
2. **Geocoding:** "City, Country" → Coordinates (lat, lon)
3. **Weather:** Coordinates → Temperature in °C
4. **Conversion:** °C → °F
5. **YouTube:** Multi-strategy search → Filter → Rank by views
6. **Output:** Human-readable CLI report

---

## 8. Result Examples

### Example 1 – Jerusalem, Israel
**User Input:**
```
City: ירושלים
Country: ישראל
```
**Normalized by Gemini:** "Jerusalem, Israel"  
**Geocoded Coordinates:** 31.76904, 35.21633  
**Weather Source:** Tomorrow.io (Israel region)  
**Temperature Result:** 22°C (71.6°F)  
**Song Found:** "ירושלים של זהב – Naomi Shemer"  
**Why:** Most famous Israeli song specifically about Jerusalem

---

### Example 2 – Berlin, Germany
**User Input:**
```
City: Berlin
Country: Germany
```
**Normalized:** "Berlin, Germany"  
**Geocoded Coordinates:** 52.52437, 13.41053  
**Weather Source:** Tomorrow.io (Germany region)  
**Temperature Result:** 11°C (52.0°F)  
**Song Found:** "AK Ausserkontrolle – Berlin"  
**Why:** Popular German rap song specifically about Berlin (7M+ views)

---

### Example 3 – Modiin, Israel
**User Input:**
```
City: מודיעין
Country: ישראל
```
**Normalized:** "Modiin, Israel"  
**Geocoded Coordinates:** 31.89385, 35.01504  
**Temperature:** 23.9°C (75.0°F)  
**Song:** Found relevant Israeli song about the city  
**Explanation:** System correctly interpreted Hebrew text and geocoded the location

---

### Example 4 – New York, USA
**User Input:**
```
City: New York
Country: USA
```
**Normalized:** "New York, United States"  
**Temperature:** 18°C (64.4°F)  
**Song Found:** "New York, New York – Frank Sinatra"  
**Why:** Most iconic song about New York City

---

## 9. Learning Demonstration

| Test Case              | Input                       | AI Behavior                                    | Result                              |
| ---------------------- | --------------------------- | ---------------------------------------------- | ----------------------------------- |
| Multilingual Support   | "בת ים, ישראל"              | Gemini translates to "Bat Yam, Israel"         | ✅ Correct normalization            |
| Encoding Handling      | "מודיעין, ישראל"            | Cleans UTF-8, falls back gracefully            | ✅ No encoding errors               |
| Geocoding Accuracy     | "Berlin, Germany"           | Converts to precise coordinates                | ✅ Accurate weather data            |
| Song Relevance Filter  | "London, UK"                | Filters songs that mention London in title/desc| ✅ Only relevant songs              |
| View Count Ranking     | Multiple songs found        | Sorts by viewCount, returns highest            | ✅ Most popular song shown          |
| No Song Available      | "Small Village, Country"    | No results pass relevance filter               | ⚠️ "No song found" message          |
| API Error Handling     | Invalid API key             | Graceful error message, doesn't crash          | ✅ User-friendly error              |

---

## 10. Troubleshooting

### Problem: "ModuleNotFoundError"
**Cause:** Virtual environment not activated  
**Solution:**
```bash
source .venv/bin/activate
```

### Problem: "GEMINI_API_KEY not found"
**Cause:** `.env` file missing or in wrong location  
**Solution:** Ensure `.env` is in the project root (same folder as `main.py`)

### Problem: Hebrew text displays backwards during input
**Cause:** WSL terminal doesn't support bidirectional text  
**Solution:** 
- Use **Windows Terminal** for proper Hebrew display
- Or type city names in English (Gemini still works perfectly)

### Problem: "No song found for this location"
**Cause:** The city doesn't have famous songs specifically about it  
**Expected:** This is normal for smaller cities. Try famous cities like Paris, New York, London.

### Problem: Weather API error 400
**Cause:** Geocoding failed to find the location  
**Solution:** Check spelling, try adding country name explicitly

---

## 11. Project Structure

```
L13-AI-Agent-City-Temperature-and-Song-Finder/
│
├── main.py                  # Entry point, user interaction
├── src/
│   ├── __init__.py
│   ├── agent.py             # Gemini AI coordinator
│   └── tools/
│       ├── __init__.py
│       ├── weather_tool.py  # Geocoding + Tomorrow.io
│       ├── converter_tool.py # Temperature conversion
│       └── youtube_tool.py  # YouTube search + filtering
│
├── docs/
│   ├── PRD.md               # Product Requirements Document
│   └── tasks.json           # Development task breakdown
│
├── .env                     # API keys (DO NOT COMMIT)
├── .gitignore               # Git exclusions
├── requirements.txt         # Python dependencies
└── README.md                # This file
```

---

## 12. Dependencies

All dependencies are listed in `requirements.txt`:

```
python-dotenv==1.0.0
requests==2.31.0
google-api-python-client==2.108.0
google-generativeai==0.3.1
```

---

## 13. API Rate Limits & Costs

| API                     | Free Tier Limit          | Cost After Limit |
| ----------------------- | ------------------------ | ---------------- |
| Google Gemini           | 60 requests/minute       | Paid tiers available |
| Tomorrow.io             | 500 requests/day         | Paid plans start at $59/mo |
| YouTube Data API v3     | 10,000 units/day         | $0 (quota increase possible) |
| Open-Meteo Geocoding    | Unlimited                | 100% Free        |

---

## 14. Credits

**Developed by:** Hadar Wayn  
**Course:** AI Developer Expert Course  
**Instructor:** Dr. Yoram Segal  
**Date:** October 2025

---

## 15. License

This educational project is open for academic and non-commercial use.

---

## 16. Contributing

Issues and pull requests are welcome! Please ensure:
- Code follows PEP8 style guidelines
- All API keys remain in `.env` (never committed)
- New features include error handling
- Documentation is updated accordingly

---

## 17. Contact

For questions or feedback:
- **GitHub:** [@hadarwayn](https://github.com/hadarwayn)
- **Repository:** [L13-AI-Agent-City-Temperature-and-Song-Finder](https://github.com/hadarwayn/L13-AI-Agent-City-Temperature-and-Song-Finder)

---

**⭐ If you found this project helpful, please give it a star on GitHub!**