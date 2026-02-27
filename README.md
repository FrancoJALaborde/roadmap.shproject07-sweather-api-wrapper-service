# Weather API Wrapper Service
Project url: https://roadmap.sh/projects/weather-api-wrapper-service

## Overview

This repository contains a simple RESTful Weather API built with Flask (Python).  
The API acts as a wrapper for the Visual Crossing Weather API, allowing you to fetch weather data for any city or location.  
It demonstrates how to consume third-party APIs, handle environment variables, and return pretty-formatted JSON responses.

---

## Features

- Fetch current and forecast weather data for any city or coordinates.
- Filter and display only the most relevant weather information.
- Pretty-printed JSON responses for easy reading in the browser.
- Rate limiting to prevent abuse.
- Easily configurable via `.env` file.

---

## Requirements

- Python 3.8+
- Visual Crossing Weather API key (free registration at https://www.visualcrossing.com/)
- (Optional) pipenv or venv for virtual environments

---

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/weather-api-wrapper-service.git
cd weather-api-wrapper-service

# (Optional) Create and activate a virtual environment
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```
---

## Configuration

1. Copy the `.env` file or create a new one in the project root:

```bash
cp .env.example .env
```

2. Add your Visual Crossing API key to `.env`:

```bash
WEATHER_API_KEY=your_visual_crossing_api_key
PORT=5000
```
---

## Running the Application

```bash
# From the project root
python -m app.app
```

The API will be available at:  
http://localhost:5000/api/weather/<city_code>

---

## Usage Examples

### Get weather for a city

```bash
GET http://localhost:5000/api/weather/cordoba,cordoba,argentina
```

### Get weather for a city on a specific date

```bash
GET http://localhost:5000/api/weather/cordoba,cordoba,argentina/2024-06-01
```

### Get weather for coordinates

```bash
GET http://localhost:5000/api/weather/-31.4167,-64.1833
```

---

## Example Response
```bash
json
{
    "address": "cordoba,cordoba,argentina",
    "resolvedAddress": "Córdoba, Córdoba, Argentina",
    "timezone": "America/Argentina/Cordoba",
    "currentConditions": {
        "datetime": "10:00:00",
        "temp": 22.5,
        "feelslike": 22.0,
        "humidity": 60.0,
        "conditions": "Partially cloudy"
    }
}
```
---

## Running Tests

```bash
pytest
```
---

## Customization

- To filter or format the API response, edit the `get_weather` function in `app/controllers/weather_controller.py`.
- To change rate limiting, edit the `Limiter` configuration in `app/app.py`.

---

## Troubleshooting

- If you get a 500 error, check your API key and internet connection.
- Make sure your `.env` file is present and correct.
- For pretty JSON in the browser, the API already returns indented JSON.

---
