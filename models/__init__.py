"""
Models Package (Re-exported from database.mysql.models for backward compatibility)
"""
from database.mysql.database import db, init_db
from database.mysql.models import (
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
