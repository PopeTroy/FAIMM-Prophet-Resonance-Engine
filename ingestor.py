import requests
import json
import os
import uuid
import math
import pandas as pd
from groq import Groq
from datetime import datetime

# --- SHI SECRETS RETRIEVAL ---
GH_PAT = os.getenv("GH_PAT")
GROQ_KEY = os.getenv("GROQ_API_KEY")
NASA_KEY = os.getenv("NASA_DONKI_KEY")
WEATHER_KEY = os.getenv("OPEN_WEATHER_KEY")
RAPID_KEY = os.getenv("RAPID_API_KEY")
USDA_KEY = os.getenv("USDA_API_KEY")

# Initialize Groq Client
client = Groq(api_key=GROQ_KEY)
SESSION_ID = f"SHI-{uuid.uuid4().hex[:8].upper()}"

class SHI_Auditor:
    def __init__(self):
        self.integrity = 1.0
        self.logs = []

    def quantum_refinement(self, value):
        """Quantum Stoichiometry refinement using the Golden Ratio"""
        phi = (1 + 5 ** 0.5) / 2
        return value * (1 / phi)

    def log_event(self, msg):
        self.logs.append(f"[{datetime.now().strftime('%H:%M:%S')}] {msg}")

auditor = SHI_Auditor()

def run_engine():
    auditor.log_event("Initializing AI Hive with Pandas & Groq...")
    
    # API ENDPOINTS
    weather_url = f"http://api.openweathermap.org/data/2.5/weather?q=Kempton Park,ZA&appid={WEATHER_KEY}"
    nasa_url = f"https://api.nasa.gov/DONKI/FLR?api_key={NASA_KEY}"
    terra_url = "https://api.terraquakeapi.com/v1/earthquakes/today?limit=5"

    try:
        # Data Gathering
        w_res = requests.get(weather_url).json()
        n_res = requests.get(nasa_url).json()
        t_res = requests.get(terra_url).json()

        # 1. PANDAS DATA STRUCTURING
        # We convert seismic data to a DataFrame for high-speed auditing
        df_quakes = pd.DataFrame(t_res.get('data', []))
        max_mag = df_quakes['magnitude'].max() if not df_quakes.empty else "NOMINAL"

        # 2. QUANTUM REFINEMENT
        temp_refined = auditor.quantum_refinement(w_res['main']['temp'] - 273.15)
        
        # 3. GROQ NARRATIVE SYNTHESIS
        chat_completion = client.chat.completions.create(
            messages=[{
                "role": "system",
                "content": "You are the Visionary Journalist. Synthesize solar, seismic, and stoichiometric data into a brief prophecy."
            }, {
                "role": "user",
                "content": f"Solar: {n_res[-1]['classType'] if n_res else 'Stable'}. Seismic: {max_mag}. Temp: {temp_refined}Q."
            }],
            model="llama3-8b-8192",
        )
        visionary_report = chat_completion.choices[0].message.content

        # HIVE PAYLOAD
        hive_payload = {
            "session_id": SESSION_ID,
            "timestamp": datetime.utcnow().isoformat(),
            "integrity_score": round(auditor.integrity, 4),
            "faimm_modes": {
                "scientist": {"reading": f"{round(temp_refined, 2)}°Q", "status": "REFINED"},
                "urban_planner": {"reading": f"Max_Mag: {max_mag}", "status": "AUDITED"},
                "journalist": {
                    "headline": "GROQ-SYNTHESIZED PROPHESY",
                    "content": visionary_report
                }
            },
            "audit_trail": auditor.logs
        }

        with open('faimm-logic.json', 'w') as f:
            json.dump(hive_payload, f, indent=4)
        
        auditor.log_event("Self-Healing Cycle Complete.")

    except Exception as e:
        auditor.log_event(f"System Drift: {str(e)}")

if __name__ == "__main__":
    run_engine()
