
import asyncio
import json
import requests
from bs4 import BeautifulSoup
from playwright.async_api import async_playwright

# Configuration
TARGET_URL = "https://cinematicket.org/movie/detail/8702"  # A specific movie page

async def audit_strategy_a_and_b():
    """
    Strategy A & B Probe:
    Launches a headless browser to intercept background network traffic.
    It looks for 'XHR' or 'Fetch' requests returning JSON (The Internal API).
    """
    print("\n" + "="*30)
    print("🕵️  AUDITING STRATEGY A & B (Internal API & Tokens)")
    print("="*30)
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        # Define a handler to analyze every network response
        async def handle_response(response):
            try:
                # We only care about JSON responses (APIs usually return JSON)
                if "application/json" in response.headers.get("content-type", ""):
                    # Filter out google/analytics to reduce noise
                    if "cinematicket.org" in response.url:
                        print(f"\n[+] FOUND INTERNAL API ENDPOINT: {response.url}")
                        
                        # Check for Security Tokens (Strategy B)
                        request_headers = await response.request.all_headers()
                        auth_header = request_headers.get('authorization')
                        
                        if auth_header:
                            print(f"    ⚠️  Auth Token Detected! Strategy B required.")
                            print(f"    🔑  Token Format: {auth_header[:20]}...")
                        else:
                            print(f"    ✅  No Auth Token found. Strategy A (Direct API) is likely valid!")
            except Exception as e:
                pass

        # Attach the handler
        page.on("response", handle_response)

        print(f"Loading {TARGET_URL}...")
        await page.goto(TARGET_URL, wait_until="networkidle")
        await browser.close()

def audit_strategy_c():
    """
    Strategy C Probe:
    Fetches the static HTML and looks for the 'Goldmine' JSON-LD script tag.
    """
    print("\n" + "="*30)
    print("⛏️  AUDITING STRATEGY C (JSON-LD Extraction)")
    print("="*30)

    try:
        response = requests.get(TARGET_URL)
        if response.status_code != 200:
            print(f"[-] Failed to fetch page. Status: {response.status_code}")
            return

        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Look for the specific Schema.org script tag
        json_ld = soup.find('script', type='application/ld+json')
        
        if json_ld:
            data = json.loads(json_ld.string)
            print("[+] SUCCESS: JSON-LD Data found!")
            print(f"    Movie Name: {data.get('name', 'Unknown')}")
            print(f"    Description Found: {'Yes' if data.get('description') else 'No'}")
            print("    ✅ Strategy C is VIABLE and easiest for initial data.")
        else:
            print("[-] No JSON-LD tag found in HTML. Strategy C failed.")

    except Exception as e:
        print(f"[-] Error: {e}")

if __name__ == "__main__":
    # Run Strategy C (Static) first
    audit_strategy_c()
    
    # Run Strategy A/B (Dynamic) second
    asyncio.run(audit_strategy_a_and_b())