from database.models import Movie, Person, MovieCast, Cinema, Showtime
from datetime import datetime

def map_api_movie_to_db(api_data: dict) -> Movie:
    """Maps the movie JSON object to our Movie SQLAlchemy model."""
    movie_details = api_data.get('movie', {})
    
    return Movie(
        cinematicket_id=movie_details.get('id'),
        title_fa=movie_details.get('name'),
        title_en=movie_details.get('en_name'),
        description=movie_details.get('description'),
        duration_minutes=movie_details.get('duration'),
        rating_score=str(round(movie_details.get('movie_rate', 0), 2)), # Convert float to string for consistency
        cover_image_url=movie_details.get('poster_thumbnail', {}).get('desktop_url')
    )

def map_api_people_to_db(api_data: dict) -> list[tuple[Person, str]]:
    """
    Extracts all people (actors, directors) from the movie JSON
    and maps them to Person objects.
    Returns a list of tuples: (Person_Object, role_string)
    """
    movie_details = api_data.get('movie', {})
    people_list = []
    
    # Map Directors
    directors = movie_details.get('directors', [])
    for director in directors:
        person_obj = Person(
            cinematicket_id=director.get('id'),
            name=director.get('full_name')
        )
        people_list.append((person_obj, 'DIRECTOR'))
        
    # Map Actors
    actors = movie_details.get('actors', [])
    for actor in actors:
        person_obj = Person(
            cinematicket_id=actor.get('id'),
            name=actor.get('full_name'),
            image_url=actor.get('profile_photo', {}).get('desktop_url')
        )
        people_list.append((person_obj, 'ACTOR'))
        
    return people_list

# Note: We will create a map_api_showtimes_to_db function in the next phase.

def map_api_showtimes_to_db(api_data: dict, movie_db_id: int):
    """
    Parses the complex nested structure of cinemas and showtimes.
    Returns a list of (Cinema, [Showtime]) tuples.
    """
    days_list = api_data.get('cinemas', []) # List of dates
    
    results = []
    
    for day_obj in days_list:
        date_str = day_obj.get('date') # e.g., "2025-12-16"
        
        # Iterate through cinemas for this day
        for cinema_wrapper in day_obj.get('cinemas', []):
            cinema_data = cinema_wrapper.get('cinema', {})
            schedules = cinema_wrapper.get('halls', [])
            
            # 1. Prepare Cinema Object
            cinema_obj = Cinema(
                cinematicket_id=cinema_data.get('id'),
                name=cinema_data.get('name_fa'),
                address=cinema_data.get('address'),
                phone=cinema_data.get('phone'),
                city=cinema_data.get('city_name'), # Check if API provides city
                geo_lat=str(cinema_data.get('latitude')) if cinema_data.get('latitude') else None,
                geo_lon=str(cinema_data.get('longitude')) if cinema_data.get('longitude') else None,
                capacity=cinema_data.get('capacity')
            )
            
            # 2. Prepare Showtime Objects
            showtime_objs = []
            for sans in schedules:
                # Handle price (sometimes it's nested or named differently)
                price = sans.get('price')
                
                # Parse time
                # The API likely gives specific datetime, or we combine date_str + time
                # For now, let's assume 'sans_time' or similar exists.
                # If the API gives a full ISO string, use that.
                # Adjust 'start_time' parsing based on inspection of your JSON file.
                
                showtime = Showtime(
                    cinematicket_id=sans.get('id'),
                    movie_id=movie_db_id,
                    hall_name=sans.get('hall_name'),
                    price=price,
                    buy_link=sans.get('buy_link'),
                    # We might need to construct datetime if only HH:MM is provided
                    # start_time = ... 
                )
                showtime_objs.append(showtime)
                
            results.append((cinema_obj, showtime_objs))
            
    return results