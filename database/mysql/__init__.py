"""
MySQL / Relational Database Package
Exports SQLAlchemy ORM models, database session management, and MySQL connection utilities.
"""
from .database import db, init_db
from .models import (
    User,
    KGEntity,
    KGRelationship,
    ChatMessage,
    Feedback,
    Notice,
    PlacementRecord,
    StudyMaterial
)

__all__ = [
    'db',
    'init_db',
    'User',
    'KGEntity',
    'KGRelationship',
    'ChatMessage',
    'Feedback',
    'Notice',
    'PlacementRecord',
    'StudyMaterial'
]
