from db_connect import database
from mysql.connector import Error

class RequestModel:
    @staticmethod
    def submit_request(patient_id, request_type):
        conn = database.get_connection()
        if not conn:
            return False

        try:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO Doctor_Request (patient_id, request_type)
                VALUES (%s, %s)
            """, (patient_id, request_type))
            conn.commit()
            return True
        except Error as e:
            print(f"Database error: {e}")
            return False
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()
