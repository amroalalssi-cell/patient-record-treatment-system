"""
File: auth_controller.py
Module: User & Security Management Package
Author: Amro Khalid AlAssi (120230526)
Description: Implements user login verification and Role-Based Access Control (RBAC).
"""

import hashlib

class AuthController:
    def __init__(self, db_manager):
        self.db = db_manager
        self.active_user = None
        self.failed_attempts = 0

    def authenticateUser(self, username, password):
        """Validates credentials against database records using SHA-256 hashing."""
        conn = self.db.connect()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT user_id, password_hash, role, is_active FROM user_accounts WHERE username = ?",
            (username,)
        )
        record = cursor.fetchone()
        conn.close()

        input_hash = hashlib.sha256(password.encode()).hexdigest()

        if record and record[3] == 1 and record[1] == input_hash:
            self.failed_attempts = 0
            self.active_user = {
                "userID": record[0],
                "username": username,
                "role": record[2]
            }
            return True
        else:
            self.failed_attempts += 1
            return False

    def logoutUser(self):
        """Terminates the current active user session."""
        self.active_user = None
