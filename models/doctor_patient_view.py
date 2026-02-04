from flask import Blueprint, render_template, request, redirect, url_for
from db_connect import database
from mysql.connector import Error
import base64

doctor_patient_view_bp = Blueprint('doctor_patient_view', __name__)


@doctor_patient_view_bp.route('/doctor/patient/<int:patient_id>', methods=['GET', 'POST'])
def view_patient_details(patient_id):
    conn = database.get_connection()
    if not conn:
        return render_template('error.html', message='Database connection failed'), 500

    try:
        cursor = conn.cursor(dictionary=True)

        # Fetch patient info
        cursor.execute("SELECT name, age, gender, email FROM Patient WHERE patient_id = %s", (patient_id,))
        patient = cursor.fetchone()
        if not patient:
            return render_template('error.html', message='Patient not found'), 404

        # Handle form submissions
        if request.method == 'POST':
            if 'medicine_name' in request.form:
                cursor.execute("""
                    INSERT INTO Patient_Medicine (patient_id, medicine_name, dosage, duration)
                    VALUES (%s, %s, %s, %s)
                """, (
                    patient_id,
                    request.form['medicine_name'],
                    request.form['dosage'],
                    request.form['duration']
                ))

            elif 'test_name' in request.form:
                cursor.execute("""
                    INSERT INTO Patient_Test (patient_id, test_name)
                    VALUES (%s, %s)
                """, (patient_id, request.form['test_name']))

            elif 'delete_medicine' in request.form:
                cursor.execute("""
                    DELETE FROM Patient_Medicine 
                    WHERE patient_id = %s AND medicine_name = %s
                """, (patient_id, request.form['delete_medicine']))

            elif 'delete_test' in request.form:
                cursor.execute("""
                    DELETE FROM Patient_Test 
                    WHERE patient_id = %s AND test_name = %s
                """, (patient_id, request.form['delete_test']))
           
           
           
            elif 'delete_mri' in request.form:
                cursor.execute("""
                    DELETE FROM patient_mri
                    WHERE report_id = %s AND patient_id = %s
                """, (request.form['delete_mri'], patient_id))



            conn.commit()
            return redirect(url_for('login.doctor_patient_view.view_patient_details', patient_id=patient_id))

        # Fetch data for display
        cursor.execute("SELECT scan_text FROM PT_OCR_Scan WHERE patient_id = %s", (patient_id,))
        ocr_results = [row['scan_text'] for row in cursor.fetchall()]

        cursor.execute("""
            SELECT medicine_name, dosage, duration 
            FROM Patient_Medicine 
            WHERE patient_id = %s
        """, (patient_id,))
        medicines = cursor.fetchall()

        cursor.execute("SELECT test_name FROM Patient_Test WHERE patient_id = %s", (patient_id,))
        tests = [row['test_name'] for row in cursor.fetchall()]

  # Fetch MRI reports
        cursor.execute("""
            SELECT report_id, diagnosis, confidence, original_mri, tumor_detected_image, created_at
            FROM patient_mri
            WHERE patient_id = %s
        """, (patient_id,))
        mri_reports = cursor.fetchall()

        # Convert images to base64 strings for display
        for report in mri_reports:
            report['original_mri'] = base64.b64encode(report['original_mri']).decode('utf-8') if report['original_mri'] else None
            report['tumor_detected_image'] = base64.b64encode(report['tumor_detected_image']).decode('utf-8') if report['tumor_detected_image'] else None

        return render_template("doctor_patient_view.html",
                               patient=patient,
                               ocr_results=ocr_results,
                               medicines=medicines,
                               tests=tests,
                               mri_reports=mri_reports)


    except Error as e:
        print(f"❌ DB Error: {e}")
        return render_template('error.html', message='Database error occurred'), 500

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()




