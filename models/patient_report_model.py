from db_connect import database

class PatientReportModel:
    @staticmethod
    def save_report_binary(patient_id, diagnosis, confidence, original_mri_data, tumor_image_data):
        try:
            conn = database.get_connection()
            if conn is None:
                print("❌ Database connection failed.")
                return False

            cursor = conn.cursor()
            sql = """INSERT INTO patient_mri
                     (patient_id, diagnosis, confidence, original_mri, tumor_detected_image)
                     VALUES (%s, %s, %s, %s, %s)"""
            cursor.execute(sql, (patient_id, diagnosis, confidence, original_mri_data, tumor_image_data))
            conn.commit()

            print("[SUCCESS] Report saved to database!")
            return True, "Report saved successfully"
        except Exception as e:
            print(f"[ERROR] Error saving report: {e}")
            return False, str(e)
        finally:
            if conn:
                conn.close()
