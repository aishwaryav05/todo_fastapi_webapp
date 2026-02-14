from sqlalchemy import Column, Integer, String, Boolean
from database import Base


class Todo(Base):
    __tablename__ = "todos"
    id = Column(Integer, primary_key=True, index=True) 
    title = Column(String, nullable=False)
    description = Column(String)
    completed = Column(Boolean, default=False)

# This code defines a Todo table using SQLAlchemy, where each field represents a column in the database. It creates a structured table with an ID, title, description, and a completion status to store and manage todo tasks.
