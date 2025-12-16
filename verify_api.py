import requests
import json

# The endpoint you discovered
API_URL = "https://cinematicket.org/api/v1/cinematicket/home/movies/8702/?"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json"
}

try:
    print(f"🚀 Sending GET request to {API_URL}...")
    response = requests.get(API_URL, headers=headers, timeout=10)
    
    if response.status_code == 200:
        data = response.json()
        print("✅ SUCCESS! API is Open.")
        
        # Save the JSON structure to a file so we can map it to our DB models
        with open("movie_data_sample.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        print("📁 JSON saved to 'movie_data_sample.json'. Please examine keys.")
    else:
        print(f"❌ Failed: {response.status_code}")
        print(response.text)

except Exception as e:
    print(f"❌ Error: {e}")