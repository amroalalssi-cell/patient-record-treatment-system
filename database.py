

import sqlite3
import hashlib

class DatabaseManager:
    def __init__(self, db_path="clinic_records.db"):
        self.db_path = db_path
        self.setup_tables()

    def connect(self):
        """Establishes and returns a connection to the SQLite database."""
        return sqlite3.connect(self.db_path)

    def setup_tables(self):
        """Creates UserAccount and MedicalRecord tables if they do not exist."""
        conn = self.connect()
        cursor = conn.cursor()

        # Table 1: User Accounts for Authentication
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS user_accounts (
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL,
                is_active INTEGER DEFAULT 1
            )
        """)

        # Table 2: Electronic Health Records (EHR)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS medical_records (
                record_id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id TEXT NOT NULL,
                patient_name TEXT NOT NULL,
                medical_history TEXT NOT NULL,
                allergies TEXT,
                treatment_plan TEXT NOT NULL,
                last_updated TEXT NOT NULL
            )
        """)

        # Seed default doctor account (Username: dr_amro | Password: 123456)
        hashed_pw = hashlib.sha256("123456".encode()).hexdigest()
        cursor.execute("""
            INSERT OR IGNORE INTO user_accounts (username, password_hash, role, is_active)
            VALUES (?, ?, ?, ?)
        """, ("dr_amro", hashed_pw, "Doctor", 1))

        conn.commit()
        conn.close()
