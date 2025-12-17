import requests
from scraper.client import api_client

def fetch_active_movie_ids():
    """
    Hits the home page API to find currently playing movies.
    Returns a set of Movie IDs.
    """
    print("🔍 Scanning Homepage for Active Movies...")
    
    # This endpoint usually contains the "sliders" and lists of movies
    url = "https://cinematicket.org/api/v1/cinematicket/home"
    
    try:
        data = api_client._make_request("GET", "cinematicket/home")
        
        found_ids = set()
        
        # The home page is dynamic (rows of sliders). We iterate through everything.
        rows = data.get('rows', [])
        for row in rows:
            # We look for rows that contain lists of items
            items = row.get('items', [])
            for item in items:
                # Identify if this item is a movie
                # Usually has 'type': 'movie' or 'identifier' structure
                if item.get('type') == 'movie' or item.get('type') == 'cinema_movie':
                    m_id = item.get('id')
                    title = item.get('title') or item.get('name')
                    if m_id:
                        found_ids.add(m_id)
                        print(f"   -> Found Movie: {m_id} - {title}")
                        
        print(f"✅ Total Unique Movies Found: {len(found_ids)}")
        return list(found_ids)

    except Exception as e:
        print(f"❌ Discovery Failed: {e}")
        return []

if __name__ == "__main__":
    ids = fetch_active_movie_ids()
    print("Copy these IDs to your main loop or database queue.")
    print(ids)