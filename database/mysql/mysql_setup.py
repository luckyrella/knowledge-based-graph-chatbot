#!/usr/bin/env python3
"""
MySQL Setup and Verification Utility
Tests connection to MySQL and initializes all tables and seed records via SQLAlchemy.

Usage:
    python database/mysql/mysql_setup.py
"""
import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Ensure project root is in sys.path
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parents[1] if (SCRIPT_DIR.parents[1] / ".env").exists() else SCRIPT_DIR.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

load_dotenv(PROJECT_ROOT / ".env")

from flask import Flask
from config import Config
from database.mysql.database import db, init_db
from database.mysql.models.user import User

def setup_mysql():
    print("=" * 65)
    print("SPHOORTHY ENGINEERING COLLEGE - MYSQL INITIALIZER")
    print("=" * 65)

    uri = Config.SQLALCHEMY_DATABASE_URI
    print(f"\n[INFO] Configured Database URI: {uri}")

    if not uri.startswith("mysql"):
        print("[WARNING] Current configuration is not MySQL.")
        print("To target MySQL, please set MYSQL_DATABASE or DATABASE_URL in your .env:")
        print("   DATABASE_URL=mysql+pymysql://<user>:<password>@<host>:3306/<database>")
        print("   (e.g., DATABASE_URL=mysql+pymysql://root:password@localhost:3306/campus_kg)")
        print("\nProceeding with current configured database...")

    app = Flask(__name__)
    app.config.from_object(Config)
    init_db(app)

    with app.app_context():
        try:
            print("\n[INFO] Creating tables from models if they do not exist...")
            db.create_all()
            print("[SUCCESS] All MySQL / SQLAlchemy tables verified successfully!")

            admin = User.query.filter_by(username='admin').first()
            if not admin:
                print("[INFO] Creating default admin user...")
                admin = User(
                    username='admin',
                    email='admin@sphoorthyengg.ac.in',
                    role='admin'
                )
                admin.set_password('admin123')
                db.session.add(admin)
                db.session.commit()
                print("[SUCCESS] Default admin user created (Username: admin, Password: admin123)")
            else:
                print(f"[INFO] Admin user already exists (ID: {admin.id}, Email: {admin.email})")

            print("\n[SUCCESS] Database setup complete and verified!")

        except Exception as e:
            print(f"\n[ERROR] Database error: {e}")
            print("Please ensure MySQL server is running and the database exists.")
            sys.exit(1)

    print("=" * 65)

if __name__ == '__main__':
    setup_mysql()
