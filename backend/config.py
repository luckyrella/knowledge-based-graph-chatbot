import os
from pathlib import Path

# Resolve project root
CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent if CURRENT_DIR.name == 'backend' else CURRENT_DIR

INSTANCE_DIR = PROJECT_ROOT / 'instance'
INSTANCE_DIR.mkdir(exist_ok=True)

SQLITE_DB_PATH = PROJECT_ROOT / 'database' / 'sqlite' / 'campus_kg.db'
if not SQLITE_DB_PATH.exists():
    SQLITE_DB_PATH = INSTANCE_DIR / 'campus_kg.db'

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # ── Database URI Resolution (MySQL, PostgreSQL, SQLite) ───────────────────
    _db_url = os.environ.get('DATABASE_URL')
    if _db_url:
        if _db_url.startswith('postgres://'):
            _db_url = _db_url.replace('postgres://', 'postgresql+psycopg://', 1)
        elif _db_url.startswith('postgresql://') and not _db_url.startswith('postgresql+'):
            _db_url = _db_url.replace('postgresql://', 'postgresql+psycopg://', 1)
    elif os.environ.get('MYSQL_DATABASE'):
        mysql_user = os.environ.get('MYSQL_USER', 'root')
        mysql_pwd = os.environ.get('MYSQL_PASSWORD', '')
        mysql_host = os.environ.get('MYSQL_HOST', 'localhost')
        mysql_port = os.environ.get('MYSQL_PORT', '3306')
        mysql_db = os.environ.get('MYSQL_DATABASE', 'campus_kg')
        _db_url = f"mysql+pymysql://{mysql_user}:{mysql_pwd}@{mysql_host}:{mysql_port}/{mysql_db}"

    SQLALCHEMY_DATABASE_URI = (
        _db_url or
        f'sqlite:///{SQLITE_DB_PATH.as_posix()}'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')
    GEMINI_MODEL = os.environ.get('GEMINI_MODEL', 'gemini-2.5-flash')
    GEMINI_EMBEDDING_MODEL = os.environ.get('GEMINI_EMBEDDING_MODEL', 'gemini-embedding-001')
    GEMINI_EMBEDDING_DIM = int(os.environ.get('GEMINI_EMBEDDING_DIM', '768'))
    VECTOR_DB_PATH = os.environ.get(
        'VECTOR_DB_PATH',
        str((INSTANCE_DIR / 'vector_store.db').as_posix())
    )
    ENABLE_RAG_LLM = os.environ.get('ENABLE_RAG_LLM', 'true').lower() in ('1', 'true', 'yes')
    RAG_TOP_K = int(os.environ.get('RAG_TOP_K', '5'))

    # ── Neo4j Cloud / Local Graph Database Configuration ──────────────────────
    NEO4J_URI = os.environ.get('NEO4J_URI') # e.g. neo4j+s://xxxx.databases.neo4j.io
    NEO4J_USERNAME = os.environ.get('NEO4J_USERNAME', 'neo4j')
    NEO4J_PASSWORD = os.environ.get('NEO4J_PASSWORD')
    NEO4J_DATABASE = os.environ.get('NEO4J_DATABASE', 'neo4j')

    # ── Rate Limiting (Production Security) ──────────────────────────────────
    RATELIMIT_DEFAULT = os.environ.get('RATELIMIT_DEFAULT', '300 per hour; 60 per minute')
    RATELIMIT_STORAGE_URI = os.environ.get('REDIS_URL', 'memory://')
