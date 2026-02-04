from db_connect import database
from mysql.connector import Error

class PtOcrModel:
    @staticmethod
    def save_ocr_result(patient_id, ocr_text):
        conn = database.get_connection()
        if conn:
            try:
                cursor = conn.cursor()
                # Modified query to match your actual table structure
                cursor.execute(
                    "INSERT INTO pt_ocr_scan (patient_id, scan_text) VALUES (%s, %s)",
                    (patient_id, ocr_text)
                )
                conn.commit()
                return True
            except Error as e:
                print(f"Database error: {e}")
                conn.rollback()
                return False
            finally:
                if conn.is_connected():
                    cursor.close()
                    conn.close()
        return False