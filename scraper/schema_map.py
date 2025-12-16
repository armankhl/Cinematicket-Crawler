from database.models import Movie, Person, MovieCast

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