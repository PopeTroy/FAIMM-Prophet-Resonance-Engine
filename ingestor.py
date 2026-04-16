import requests
import json
from datetime import datetime

# API CONFIGURATION
NASA_KEY = "WEw6Xak1KYqAQjhPNXemnmDrD0jrcC8Hd0teLukt"
RAPID_API_KEY = "2fc5c808c5msh7bbefb17241972cp1502c2jsnb245ef90a15a"
OPEN_WEATHER_KEY = "aecffc44f5086df1619ba54cb502da6c"

def get_faimm_data():
    # 1. Scientist: Atmospheric Check (OpenWeather)
    # Defaulting to Kempton Park, Gauteng for local resonance
    weather_url = f"http://api.openweathermap.org/data/2.5/weather?q=Kempton Park,ZA&appid={OPEN_WEATHER_KEY}"
    weather_data = requests.get(weather_url).json()
    
    # 2. Visionary Journalist: Space Weather (NASA DONKI)
    nasa_url = f"https://api.nasa.gov/DONKI/FLR?api_key={NASA_KEY}"
    nasa_data = requests.get(nasa_url).json()
    flare_status = "STABLE" if not nasa_data else f"FLARE DETECTED: {nasa_data[-1]['classType']}"
    
    # 3. Urban Planner: Geolocation/Distance (GeoDB)
    # Checking distance from Analog Site to Command Center
    geo_url = "https://wft-geo-db.p.rapidapi.com/v1/geo/places/Q60/distance?toPlaceId=Q39167"
    headers = {
        "x-rapidapi-key": RAPID_API_KEY,
        "x-rapidapi-host": "wft-geo-db.p.rapidapi.com"
    }
    geo_res = requests.get(geo_url, headers=headers).json()
    
    # PRCE LOGIC: Synthesis
    resonance_score = 0.95 if flare_status == "STABLE" else 0.45
    
    # BUILD THE JSON STRUCTURE
    output = {
        "system_status": "ACTIVE",
        "last_resonance_sync": datetime.utcnow().isoformat() + "Z",
        "faimm_modes": {
            "scientist": {
                "reading": f"Temp: {weather_data['main']['temp']}K | Humidity: {weather_data['main']['humidity']}%",
                "status": "SPECTROSCOPY NOMINAL"
            },
            "urban_planner": {
                "reading": f"Analog Distance Sync: {geo_res.get('data', 'CALIBRATING')} km",
                "status": "GEOSPATIAL ALIGNMENT ACTIVE"
            },
            "journalist": {
                "headline": "THE PROPHET SPEAKS: SOLAR HARMONY ACHIEVED",
                "content": f"The PRCE confirms {flare_status}. The UESP protocol has successfully bridged local stoichiometry with celestial radiation. Habitability is optimized."
            }
        },
        "prce_prediction": {
            "probability": resonance_score,
            "event": "Dimensional Stability Maintained"
        }
    }
    
    with open('faimm-logic.json', 'w') as f:
        json.dump(output, f, indent=4)
    print("UESP PRCE Sync Complete.")

if __name__ == "__main__":
    get_faimm_data()
