"""
File: main.py
Module: Boundary Views & Application Entry Point
Author: Amro Khalid AlAssi (120230526)
Description: Console-based user interface connecting LoginView and EHRView to controllers.
"""

from database import DatabaseManager
from auth_controller import AuthController
from ehr_controller import EHRController

class SystemUI:
    def __init__(self):
        self.db = DatabaseManager()
        self.auth = AuthController(self.db)
        self.ehr = EHRController(self.db)

    def showLoginScreen(self):
        """Displays login prompt until valid credentials are provided."""
        print("==================================================")
        print("      PATIENT RECORD AND TREATMENT SYSTEM         ")
        print("==================================================")

        while not self.auth.active_user:
            print("\n[Login Screen]")
            username = input("Enter Username: ")
            password = input("Enter Password: ")

            if self.auth.authenticateUser(username, password):
                role = self.auth.active_user["role"]
                print(f"\n--> Access Granted! Welcome, {username} ({role}).")
            else:
                print(f"\n--> Access Denied! Invalid credentials (Attempts: {self.auth.failed_attempts}).")

    def showMainDashboard(self):
        """Displays main options menu for authorized medical staff."""
        while self.auth.active_user:
            print("\n--------------------------------------------------")
            print("Main Options Menu:")
            print("1. Create / Add Patient EHR")
            print("2. Search Patient Medical Record")
            print("3. Logout & Exit System")
            print("--------------------------------------------------")

            choice = input("Choose an option (1-3): ")

            if choice == "1":
                self.showEHRDataEntry()
            elif choice == "2":
                self.showEHRSearch()
            elif choice == "3":
                self.auth.logoutUser()
                print("\n--> Logged out successfully. Goodbye!")
            else:
                print("\n--> Invalid option. Please enter 1, 2, or 3.")

    def showEHRDataEntry(self):
        """Data entry screen for creating a new patient health record."""
        print("\n[Patient EHR Data Entry Screen]")
        p_id = input("Patient ID (e.g., P-2026): ")
        p_name = input("Patient Full Name: ")
        history = input("Medical History: ")
        allergies = input("Known Allergies (press Enter if None): ") or "None"
        plan = input("Treatment Plan: ")

        success, feedback = self.ehr.savePatientEHR(p_id, p_name, history, allergies, plan)
        print(f"\n--> {feedback}")

    def showEHRSearch(self):
        """Displays existing EHR records for a given Patient ID."""
        print("\n[Search Patient Record]")
        p_id = input("Enter Patient ID: ")
        records = self.ehr.searchPatient(p_id)

        if not records:
            print(f"\n--> No records found for Patient ID: {p_id}")
        else:
            for rec in records:
                print("\n==================================================")
                print(f"Record ID      : {rec[0]}")
                print(f"Patient        : {rec[2]} (ID: {rec[1]})")
                print(f"Medical History: {rec[3]}")
                print(f"Allergies      : {rec[4]}")
                print(f"Treatment Plan : {rec[5]}")
                print(f"Last Updated   : {rec[6]}")
                print("==================================================")

if __name__ == "__main__":
    app = SystemUI()
    app.showLoginScreen()
    app.showMainDashboard()
