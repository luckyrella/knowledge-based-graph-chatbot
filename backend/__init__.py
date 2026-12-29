"""
Backend Application Package
Contains core server factory, authentication, admin/faculty/hod portals, and knowledge graph engine.
"""
from .app import create_app

__all__ = ['create_app']
