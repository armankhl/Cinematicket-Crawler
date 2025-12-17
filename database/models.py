from sqlalchemy import Column, Integer, String, Boolean, Text, ForeignKey, JSON, DateTime, BigInteger
from sqlalchemy.orm import relationship, declarative_base
from datetime import datetime

Base = declarative_base()

class Movie(Base):
    __tablename__ = 'movies'

    id = Column(Integer, primary_key=True)
    cinematicket_id = Column(Integer, unique=True, index=True, nullable=False) # The ID from the site (e.g. 8702)
    title_fa = Column(String(255))
    title_en = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)
    release_date = Column(String(50), nullable=True) # Keeping as string for Jalali dates initially
    duration_minutes = Column(Integer, nullable=True)
    rating_score = Column(String(10), nullable=True)
    cover_image_url = Column(String(500), nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    showtimes = relationship("Showtime", back_populates="movie")
    casts = relationship("MovieCast", back_populates="movie")

class Cinema(Base):
    __tablename__ = 'cinemas'

    id = Column(Integer, primary_key=True)
    cinematicket_id = Column(Integer, unique=True, index=True, nullable=False)
    name = Column(String(255))
    address = Column(Text, nullable=True)
    city = Column(String(100), nullable=True)
    capacity = Column(Integer, nullable=True)
    phone = Column(String(50), nullable=True)
    geo_lat = Column(String(50), nullable=True)
    geo_lon = Column(String(50), nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    showtimes = relationship("Showtime", back_populates="cinema")

class Person(Base):
    """ Actors, Directors, etc. """
    __tablename__ = 'people'

    id = Column(Integer, primary_key=True)
    cinematicket_id = Column(Integer, unique=True, index=True)
    name = Column(String(255))
    bio = Column(Text, nullable=True)
    image_url = Column(String(500), nullable=True)

class MovieCast(Base):
    """ Junction table for Movie <-> Person """
    __tablename__ = 'movie_cast'

    id = Column(Integer, primary_key=True)
    movie_id = Column(Integer, ForeignKey('movies.id'))
    person_id = Column(Integer, ForeignKey('people.id'))
    role = Column(String(50)) # 'ACTOR', 'DIRECTOR', etc.
    
    movie = relationship("Movie", back_populates="casts")
    person = relationship("Person")

class Showtime(Base):
    __tablename__ = 'showtimes'

    id = Column(BigInteger, primary_key=True) # Using BigInt as session IDs can be large
    cinematicket_id = Column(BigInteger, unique=True, index=True)
    movie_id = Column(Integer, ForeignKey('movies.id'))
    cinema_id = Column(Integer, ForeignKey('cinemas.id'))
    
    hall_name = Column(String(100), nullable=True)
    start_time = Column(DateTime, nullable=True)
    price = Column(Integer, nullable=True)
    buy_link = Column(String(500), nullable=True)
    
    # Snapshot time (important for price tracking)
    scraped_at = Column(DateTime, default=datetime.utcnow)

    movie = relationship("Movie", back_populates="showtimes")
    cinema = relationship("Cinema", back_populates="showtimes")


