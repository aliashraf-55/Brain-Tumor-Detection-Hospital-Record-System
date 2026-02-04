from db_connect import database
from mysql.connector import Error

class DoctorModel:
    @staticmethod
    def get_doctor_details(email):
        conn = database.get_connection()
        if not conn:
            return None

        try:
            cursor = conn.cursor(dictionary=True)

            # Get doctor info
            cursor.execute("""
                SELECT doctor_id, name, email, degree, specialization
                FROM Doctor 
                WHERE email = %s
            """, (email,))
            doctor = cursor.fetchone()

            if not doctor:
                return None

            doctor_id = doctor['doctor_id']

            # Get all patients assigned to this doctor
            cursor.execute("""
                SELECT patient_id, name, age, gender, email
                FROM Patient
                WHERE doctor_id = %s
            """, (doctor_id,))
            patients = cursor.fetchall()

            return {
                'doctor': doctor,
                'patients': patients
            }

        except Error as e:
            print(f"Database error: {e}")
            return None
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()
