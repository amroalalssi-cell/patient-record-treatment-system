# Patient Record and Treatment System

A Python-based Electronic Health Record (EHR) and Clinic Management prototype built completely from scratch without external frameworks, following the Entity-Control-Boundary (ECB) architectural pattern.

## Course & Author Information
* **Student:** Amro Khalid AlAssi (120230526)
* **Courses:** Software Engineering (CSCI 2313) & Web and Multimedia Engineering (WDMM 3314)
* **Supervisor:** Dr. Abdelkareem Alashqar
* **Semester:** First Semester 2026/2027

## Implemented Use Cases
1. **User Authentication (`UC-00`):** Secure login verification using SHA-256 password hashing, parameterized SQL queries, and failed-attempt tracking.
2. **Create & Search Patient EHR (`UC-01`):** Input validation for mandatory clinical fields, persistent SQLite storage, and patient record retrieval by ID.

## Project Structure
* `main.py`: Console-based Boundary views (`LoginView`, `EHRView`) and application entry point.
* `auth_controller.py`: Control class managing user login, session state, and authentication rules.
* `ehr_controller.py`: Control class handling clinical input validation, EHR insertion, and record lookup.
* `database.py`: SQLite database connection manager, schema setup, and default doctor account seeding.

## How to Run
1. Ensure **Python 3.x** is installed on your machine.
2. Clone or download this repository:
   ```bash
   git clone https://github.com/amroalalssi-cell/patient-record-treatment-system.git
   cd patient-record-treatment-system
   ```
3. Run the application:
   ```bash
   python main.py
   ```
4. **Default Login Credentials:**
   * **Username:** `dr_amro`
   * **Password:** `123456`
