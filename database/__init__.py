"""
Database Package
Provides submodules for:
  - neo4j: Graph database connections, queries, and sync scripts
  - mysql: Relational ORM models, SQL schemas, and setup utilities
  - sqlite: Local lightweight embedded database
"""
from .mysql.database import db, init_db
from .neo4j.neo4j_service import Neo4jService

__all__ = ['db', 'init_db', 'Neo4jService']
