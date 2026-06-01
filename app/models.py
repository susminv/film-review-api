from sqlalchemy import (Column, Integer, Numeric, String, DateTime, CheckConstraint, Index, ForeignKey)
from .database import Base
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

#Table for storing the reviews of films by customers. Rating is mandatory (0-5 like letterboxd)
class FilmReviews(Base):
    __tablename__ = "film_reviews"

    #Columns
    film_review_id = Column(Integer, primary_key=True, autoincrement=True, comment="Unique identifier for each film review")
    film_id = Column(Integer, ForeignKey('film.film_id', ondelete='CASCADE'), nullable=False, comment="Identifier for the film being reviewed")
    customer_id = Column(Integer, ForeignKey('customer.customer_id', ondelete='CASCADE'), nullable=False, comment="Identifier for the customer who wrote the review")
    review = Column(String(1000), nullable=True, comment="Text of the film review")
    rating = Column(Numeric(2,1), nullable=False, comment="Rating given to the film by the customer")
    attachment_filename = Column(String(255), nullable=True, comment="Filename of any attachment associated with the review")

    created_at = Column(DateTime(timezone=True),server_default=func.now(),nullable=False, comment="Timestamp when the review was created")
    updated_at = Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now(),nullable=False, comment="Timestamp when the review was last updated")

    #relationships
    film = relationship("Film", back_populates="reviews")
    customer = relationship("Customer", back_populates="reviews")

    #Constraints
    __table_args__ = (
        # Ensure that rating is between 0 and 5
        CheckConstraint('rating >= 0 AND rating <= 5 AND MOD((rating * 10)::Integer,5) = 0', name='chk_rating_range'),        
        #Indexes
        Index('idx_film_id','film_id'),
        Index('idx_customer_id','customer_id'),
    )

#Film, Customer, and Language models (very basic, just for the sake of relationships in the reviews. There are more columns in the actual tables.
class Film(Base):
    __tablename__ = "film"
    #Essential Columns
    film_id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(255), nullable=False)
    release_year = Column(Integer, nullable=False)
    language_id = Column(Integer, ForeignKey('language.language_id', ondelete='SET NULL'), nullable=True)
    #relationships
    reviews = relationship("FilmReviews", back_populates="film")
    language = relationship("Language", back_populates="film")

class Customer(Base):
    __tablename__ = "customer"
    #Essential Columns
    customer_id = Column(Integer, primary_key=True, autoincrement=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    #relationships
    reviews = relationship("FilmReviews", back_populates="customer")

class Language(Base):
    __tablename__ = "language"
    #Essential Columns
    language_id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), nullable=False)
    #relationships
    film = relationship("Film", back_populates="language")