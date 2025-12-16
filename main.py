from sqlalchemy.orm import Session
from database.connection import init_db, get_db
from database.models import Movie, Person, MovieCast
from scraper.client import api_client
from scraper.schema_map import map_api_movie_to_db, map_api_people_to_db

def upsert_person(db: Session, person_data: Person) -> Person:
    """Update or Insert a Person based on cinematicket_id."""
    db_person = db.query(Person).filter(Person.cinematicket_id == person_data.cinematicket_id).first()
    if db_person:
        # Update existing record if needed
        db_person.name = person_data.name
        db_person.image_url = person_data.image_url
        return db_person
    else:
        # Insert new record
        db.add(person_data)
        db.commit()
        db.refresh(person_data)
        return person_data

def process_movie(movie_id: int):
    """
    Main pipeline function to scrape and store data for a single movie.
    """
    db_session: Session = next(get_db())
    try:
        # 1. FETCH data from API
        api_data = api_client.get_movie_details_and_showtimes(movie_id)
        if not api_data or not api_data.get('movie'):
            print(f"No data found for movie ID {movie_id}. Skipping.")
            return

        # 2. MAP API data to DB Movie object
        movie_obj = map_api_movie_to_db(api_data)

        # 3. UPSERT Movie (Update or Insert)
        db_movie = db_session.query(Movie).filter(Movie.cinematicket_id == movie_obj.cinematicket_id).first()
        if not db_movie:
            print(f"🎬 New Movie Found: {movie_obj.title_fa}. Inserting...")
            db_session.add(movie_obj)
            db_session.commit()
            db_session.refresh(movie_obj)
            db_movie = movie_obj
        else:
            print(f"✅ Movie '{db_movie.title_fa}' already exists.")
        
        # 4. Process People (Actors/Directors)
        people_with_roles = map_api_people_to_db(api_data)
        
        for person_obj, role in people_with_roles:
            db_person = upsert_person(db_session, person_obj)
            
            # Check if this relationship already exists
            cast_link = db_session.query(MovieCast).filter_by(movie_id=db_movie.id, person_id=db_person.id, role=role).first()
            if not cast_link:
                print(f"   -> Linking {role}: {db_person.name}")
                new_cast_link = MovieCast(movie_id=db_movie.id, person_id=db_person.id, role=role)
                db_session.add(new_cast_link)
        
        db_session.commit()
        print(f"✨ Successfully processed movie ID {movie_id}.")

    finally:
        db_session.close()


if __name__ == "__main__":
    # Initialize the database (creates tables if they don't exist)
    print("Initializing database...")
    init_db()

    # --- Test the pipeline with a single movie ID ---
    TEST_MOVIE_ID = 8702
    process_movie(TEST_MOVIE_ID)