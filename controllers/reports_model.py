import base64
from db_connect import database

def get_all_reports():
    conn = database.get_connection()
    if not conn:
        return []
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM patient_mri ORDER BY created_at DESC")
    reports = cursor.fetchall()

    # Convert blob images to base64 strings
    for r in reports:
        if r['original_mri']:
            r['original_mri'] = base64.b64encode(r['original_mri']).decode('utf-8')
        if r['tumor_detected_image']:
            r['tumor_detected_image'] = base64.b64encode(r['tumor_detected_image']).decode('utf-8')

    cursor.close()
    conn.close()
    return reports
