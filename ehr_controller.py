

from datetime import datetime

class EHRController:
    def __init__(self, db_manager):
        self.db = db_manager

    def validateClinicalInput(self, patient_id, patient_name, history, plan):
        """Checks that all mandatory EHR fields are non-empty."""
        if not patient_id.strip() or not patient_name.strip():
            return False, "Error: Patient ID and Full Name are mandatory."
        if not history.strip() or not plan.strip():
            return False, "Error: Medical History and Treatment Plan cannot be empty."
        return True, "Validation Passed"

    def savePatientEHR(self, patient_id, patient_name, history, allergies, plan):
        """Inserts a validated Electronic Health Record into the database."""
        is_valid, message = self.validateClinicalInput(patient_id, patient_name, history, plan)
        if not is_valid:
            return False, message

        conn = self.db.connect()
        cursor = conn.cursor()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute("""
            INSERT INTO medical_records 
            (patient_id, patient_name, medical_history, allergies, treatment_plan, last_updated)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (patient_id, patient_name, history, allergies, plan, timestamp))

        record_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return True, f"Success: Patient EHR saved with Record ID #{record_id}."

    def searchPatient(self, patient_id):
        """Retrieves all clinical records linked to a specific Patient ID."""
        conn = self.db.connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM medical_records WHERE patient_id = ?", (patient_id,))
        results = cursor.fetchall()
        conn.close()
        return results

