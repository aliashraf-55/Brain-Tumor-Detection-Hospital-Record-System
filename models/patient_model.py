from db_connect import database
from mysql.connector import Error
from flask import session

class PatientModel:
    @staticmethod
    def get_patient_details(email):
        conn = database.get_connection()
        if not conn:
            return None

        try:
            cursor = conn.cursor(dictionary=True)

            # Get patient info using email
            cursor.execute("""
                SELECT patient_id, name, age, gender, email, doctor_id
                FROM Patient 
                WHERE email = %s
            """, (email,))
            patient = cursor.fetchone()

            if not patient:
                return None

            patient_id = patient['patient_id']
            doctor_id = patient['doctor_id']  # get doctor_id from patient
            
            patient_name = patient['name']

            
            session['patient_id'] = patient_id 
            session['patient_name'] = patient_name

            # Get tests for that patient
            cursor.execute("""
                SELECT test_name 
                FROM Patient_Test 
                WHERE patient_id = %s
            """, (patient_id,))
            tests = [row['test_name'] for row in cursor.fetchall()]

            # Get medicines for that patient
            cursor.execute("""
                SELECT medicine_name, dosage, duration 
                FROM Patient_Medicine 
                WHERE patient_id = %s
            """, (patient_id,))
            medicines = cursor.fetchall()

            # Get doctor info (if assigned)
            doctor_info = None
            if doctor_id:
                cursor.execute("""
                    SELECT name, email, degree, specialization 
                    FROM Doctor 
                    WHERE doctor_id = %s
                """, (doctor_id,))
                doctor_info = cursor.fetchone()

            return {
                'patient': patient,
                'tests': tests,
                'medicines': medicines,
                'doctor': doctor_info
            }
    
        except Error as e:
            print(f"Database error: {e}")
            return None
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()

    