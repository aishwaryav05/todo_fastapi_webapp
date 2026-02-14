from sqlalchemy import create_engine  # Used to connect FastAPI to the database

# sessionmaker creates DB sessions, declarative_base is used to create models
from sqlalchemy.orm import sessionmaker, declarative_base

from dotenv import load_dotenv  # Loads environment variables from .env file

import os  # Helps access environment variables

load_dotenv()  # Activates reading values from .env file

# Gets database connection string from .env
DATABASE_URL = os.getenv("DATABASE_URL")
 
engine = create_engine(DATABASE_URL)  # Creates connection engine to PostgreSQL

SessionLocal = sessionmaker(bind=engine, autoflush=False)
# Creates database session factory (used to interact with DB safely)

Base = declarative_base()
# Base class that all database models will inherit from
