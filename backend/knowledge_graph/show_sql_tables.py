#!/usr/bin/env python3
"""
Faculty / Viva Demonstration Script: SQL Relational Tables
Displays the actual database tables, columns, and records in tabular format.
Works with SQLite and MySQL.
"""
import sys
from pathlib import Path
from dotenv import load_dotenv

# Robust Project Root Detection
def get_project_root():
    current = Path(__file__).resolve().parent
    for p in [current] + list(current.parents):
        if (p / "requirements.txt").exists():
            return p
    return current

ROOT_DIR = get_project_root()
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
BACKEND_DIR = ROOT_DIR / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

load_dotenv(ROOT_DIR / ".env")

from config import Config
from database.mysql.database import db, init_db
from database.mysql.models.user import User
from database.mysql.models.notice import Notice
from database.mysql.models.material import StudyMaterial
from database.mysql.models.chat import ChatMessage
from flask import Flask

def print_table(title, headers, rows):
    print(f"\nTABLE: {title}")
    if not rows:
        print("   (Empty table / 0 records)")
        return

    # Calculate column widths
    col_widths = [len(h) for h in headers]
    for row in rows:
        for idx, val in enumerate(row):
            col_widths[idx] = max(col_widths[idx], len(str(val)))

    # Format borders
    sep = "+-" + "-+-".join(["-" * w for w in col_widths]) + "-+"
    header_str = "| " + " | ".join([f"{h:<{col_widths[i]}}" for i, h in enumerate(headers)]) + " |"

    print(sep)
    print(header_str)
    print(sep)
    for row in rows:
        row_str = "| " + " | ".join([f"{str(val):<{col_widths[i]}}" for i, val in enumerate(row)]) + " |"
        print(row_str)
    print(sep)

def demo_sql_tables():
    print("=" * 75)
    print("RELATIONAL / SQL DATABASE DEMO (TABLES & RECORDS)")
    print("=" * 75)
    print(f"Database URI: {Config.SQLALCHEMY_DATABASE_URI}")

    app = Flask(__name__)
    app.config.from_object(Config)
    init_db(app)

    with app.app_context():
        # 1. Users Table
        users = User.query.all()
        user_rows = [[u.id, u.username, u.email, u.role] for u in users]
        print_table("users (Role-Based Authentication)", ["id", "username", "email", "role"], user_rows)

        # 2. Notices Table
        notices = Notice.query.limit(5).all()
        notice_rows = [[n.id, n.title[:30] + ("..." if len(n.title)>30 else ""), n.department, str(n.created_at)[:10]] for n in notices]
        print_table("notices (Campus Announcements)", ["id", "title", "department", "date"], notice_rows)

        # 3. Study Materials Table
        materials = StudyMaterial.query.limit(5).all()
        mat_rows = [[m.id, m.title[:25] + ("..." if len(m.title)>25 else ""), m.department, f"Sem {m.semester}"] for m in materials]
        print_table("study_materials (Academic Notes Catalog)", ["id", "title", "department", "semester"], mat_rows)

        # 4. Chat Messages Table
        chats = ChatMessage.query.order_by(ChatMessage.created_at.desc()).limit(5).all()
        chat_rows = [[c.id, c.intent or "General", c.user_message[:30] + ("..." if len(c.user_message)>30 else ""), str(c.created_at)[:19]] for c in chats]
        print_table("chat_messages (Conversation Logs & Intent)", ["id", "intent", "user_message", "timestamp"], chat_rows)

    print("\n" + "=" * 75)
    print("[SUCCESS] Relational database tables verified.")
    print("=" * 75)

if __name__ == '__main__':
    demo_sql_tables()
