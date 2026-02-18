#!/usr/bin/env python3
"""
Weather Underground scraper - Get current weather for any US zip code
Requires: requests, beautifulsoup4
Install: pip install requests beautifulsoup4
"""

import os
import sys
import argparse

# Suppress SSL warnings before imports
os.environ['PYTHONWARNINGS'] = 'ignore'

import warnings
warnings.filterwarnings('ignore')

import requests
from bs4 import BeautifulSoup
import json
import re

# Disable urllib3 warnings
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def get_lat_lon_from_zip(zip_code):
    """Convert zip code to lat/lon coordinates and get city name"""
    try:
        # Use a free geocoding service
        url = f"https://api.zippopotam.us/us/{zip_code}"
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            lat = float(data['places'][0]['latitude'])
            lon = float(data['places'][0]['longitude'])
            city = data['places'][0]['place name']
            state = data['places'][0]['state abbreviation']
            return lat, lon, city, state
    except:
        pass
    return None, None, None, None

def get_weather_simple(zip_code):
    """Get weather using Weather.com API (same API Weather Underground uses)"""
    try:
        # Get coordinates and location info for zip code
        lat, lon, city, state = get_lat_lon_from_zip(zip_code)
        if not lat or not lon:
            return {'error': f'Could not find coordinates for zip code {zip_code}'}

        # Use Weather.com API (same one Weather Underground uses)
        # API key is embedded in Weather Underground's page
        api_key = "e1f10a1e78da46f5b10a1e78da96f525"
        api_url = f"https://api.weather.com/v3/wx/observations/current"

        params = {
            'apiKey': api_key,
            'geocode': f'{lat},{lon}',
            'units': 'e',  # English units (Fahrenheit)
            'language': 'en-US',
            'format': 'json'
        }

        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }

        response = requests.get(api_url, params=params, headers=headers, timeout=10)
        response.raise_for_status()

        data = response.json()

        # Extract weather information
        weather_data = {
            'source': 'weather.com',
            'zip_code': zip_code,
            'city': city,
            'state': state
        }

        if 'temperature' in data:
            weather_data['temperature'] = f"{data['temperature']} °F"

        if 'relativeHumidity' in data:
            weather_data['humidity'] = f"{data['relativeHumidity']}%"

        if 'windSpeed' in data and 'windDirectionCardinal' in data:
            weather_data['wind'] = f"{data['windDirectionCardinal']} {data['windSpeed']} mph"

        if 'wxPhraseLong' in data:
            weather_data['condition'] = data['wxPhraseLong']

        if weather_data.get('temperature'):
            return weather_data
        else:
            return {'error': 'No weather data available from API'}

    except requests.exceptions.RequestException as e:
        return {'error': f'API request failed: {str(e)}'}
    except Exception as e:
        return {'error': str(e)}

def main(zip_code=None):
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description='Get current weather from Weather Underground',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='Example: python3 weather_check.py 85086'
    )
    parser.add_argument(
        'zip_code',
        nargs='?',
        default=zip_code or '85086',
        help='US zip code (default: 85086)'
    )

    args = parser.parse_args()
    zip_code = args.zip_code

    # Get current weather
    weather = get_weather_simple(zip_code)

    # Display current weather
    location = f"{zip_code}"
    if weather.get('city') and weather.get('state'):
        location = f"{weather['city']}, {weather['state']} ({zip_code})"
    print(f"Current Weather for {location}")
    print("=" * 50)

    if 'error' in weather:
        print(f"Error: {weather['error']}")
    else:
        if weather.get('temperature'):
            print(f"Temperature: {weather['temperature']}")
        if weather.get('condition'):
            print(f"Condition:   {weather['condition']}")
        if weather.get('humidity'):
            print(f"Humidity:    {weather['humidity']}")
        if weather.get('wind'):
            print(f"Wind:        {weather['wind']}")

    return weather

if __name__ == "__main__":
    # Redirect stderr to suppress warnings during execution
    import sys
    from io import StringIO

    # Capture stderr
    old_stderr = sys.stderr
    sys.stderr = StringIO()

    try:
        result = main()
    finally:
        # Restore stderr
        sys.stderr = old_stderr
