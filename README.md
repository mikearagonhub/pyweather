# Weather Check

A simple Python script to fetch current weather conditions from Weather Underground for any US zip code.

## Features

- Get current weather data for any US zip code
- Displays temperature, weather conditions, humidity, and wind information
- Simple command-line interface
- No API key required

## Requirements

- Python 3.6 or higher
- requests
- beautifulsoup4

## Installation

1. Clone this repository:
```bash
git clone <your-repo-url>
cd weather-check
```

2. Install required dependencies:
```bash
pip install requests beautifulsoup4
```

Or install from requirements.txt:
```bash
pip install -r requirements.txt
```

## Usage

### Basic usage with default zip code (85086):
```bash
python3 weather_check.py
```

### Specify a zip code:
```bash
python3 weather_check.py 90210
```

### Get help:
```bash
python3 weather_check.py --help
```

## Example Output

```
Current Weather for 85086
==================================================
Temperature: 80 °F
Condition:   Partly Cloudy
Humidity:    45%
Wind:        N 10 mph
```

## How It Works

The script retrieves weather data using the Weather.com API (the same API used by Weather Underground):
1. Converts the zip code to latitude/longitude coordinates using a free geocoding service
2. Makes an API request to Weather.com's current observations endpoint
3. Parses the JSON response to extract weather information
4. Displays the formatted weather information

## Limitations

- Only works for US zip codes
- Uses Weather.com's public API (API key is embedded in Weather Underground's pages)
- Requires internet connection
- No historical data or forecasts (current weather only)
- Geocoding service must be available to convert zip codes to coordinates

## Contributing

Feel free to submit issues or pull requests if you find bugs or have suggestions for improvements.

## License

MIT License - feel free to use and modify as needed.

## Disclaimer

This script is for educational purposes. Please respect Weather Underground's terms of service and consider using their official API for production applications.
