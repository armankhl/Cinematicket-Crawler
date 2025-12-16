import os
import requests
from fake_useragent import UserAgent
from tenacity import retry, stop_after_attempt, wait_fixed
from dotenv import load_dotenv

load_dotenv()

class CinematicketClient:
    """
    A client to interact with the cinematicket.org internal API.
    Handles session management, headers, and request retries.
    """
    def __init__(self):
        self.base_url = os.getenv("BASE_API_URL")
        if not self.base_url:
            raise ValueError("BASE_API_URL not set in .env file")
            
        self.session = requests.Session()
        ua = UserAgent()
        self.session.headers.update({
            "User-Agent": ua.random,
            "Accept": "application/json",
            "Content-Type": "application/json",
        })

    @retry(stop=stop_after_attempt(3), wait=wait_fixed(2))
    def _make_request(self, method: str, endpoint: str, **kwargs):
        """A robust request method with retry logic."""
        url = f"{self.base_url}/{endpoint}"
        try:
            response = self.session.request(method, url, timeout=15, **kwargs)
            response.raise_for_status()  # Raises an HTTPError for bad responses (4xx or 5xx)
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"❌ Request failed for {url}: {e}")
            raise  # Reraises the exception to trigger tenacity's retry

    def get_movie_details_and_showtimes(self, movie_id: int):
        """
        Fetches the main movie data blob, which includes details, cast, and showtimes.
        Corresponds to the API endpoint we found.
        """
        print(f"Fetching movie details for ID: {movie_id}...")
        endpoint = f"cinematicket/home/movies/{movie_id}/"
        return self._make_request("GET", endpoint)
    
    def get_cinema_details(self, cinema_id: int):
        """
        Fetches static details for a single cinema.
        (We will discover this endpoint later, for now we have a placeholder)
        """
        print(f"Fetching cinema details for ID: {cinema_id}...")
        # NOTE: This endpoint is an assumption for now. We will verify it later.
        endpoint = f"cinemas/{cinema_id}/" 
        return self._make_request("GET", endpoint)

# Create a singleton instance to be used across the application
api_client = CinematicketClient()