"""
Re-export from database.mysql.database for backward compatibility
"""
from database.mysql.database import db, init_db

__all__ = ['db', 'init_db']
