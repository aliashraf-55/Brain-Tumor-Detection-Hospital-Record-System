from flask import Blueprint, render_template, session
from db_connect import database
import base64
import io
from fpdf import FPDF
from flask import send_file

patient_mri_reports_bp = Blueprint('patient_mri_reports', __name__)

@patient_mri_reports_bp.route('/patient/mri_reports/<int:patient_id>')
def view_mri_reports(patient_id):
    # Ensure patient can only see their own reports
    if session.get('patient_id') != patient_id:
        return "Unauthorized", 403

    conn = database.get_connection()
    if not conn:
        return "Database connection failed", 500

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT diagnosis, confidence, original_mri, tumor_detected_image, created_at
            FROM patient_mri
            WHERE patient_id = %s
            ORDER BY created_at DESC
        """, (patient_id,))
        reports = cursor.fetchall()

        user=session.get('patient_name')
          


        for report in reports:
            if report['original_mri']:
                report['original_mri'] = base64.b64encode(report['original_mri']).decode('utf-8')
            if report['tumor_detected_image']:
                report['tumor_detected_image'] = base64.b64encode(report['tumor_detected_image']).decode('utf-8')

        return render_template('patient_mri_reports.html', reports=reports)

    finally:
        cursor.close()
        conn.close()

@patient_mri_reports_bp.route('/patient/mri_report/pdf/<int:patient_id>')
def download_latest_mri_pdf(patient_id):
    if not session.get('patient_id'):
        return "Unauthorized", 403

    if session['patient_id'] != patient_id:
        return "Unauthorized", 403

    conn = database.get_connection()
    if not conn:
        return "Database connection failed", 500

    try:
        cursor = conn.cursor(dictionary=True)
        
        # Fetch patient info
        cursor.execute("""
            SELECT name, age, gender, email
            FROM patient
            WHERE patient_id = %s
        """, (patient_id,))
        patient = cursor.fetchone()
        if not patient:
            return "Patient not found", 404
        
        # Fetch latest MRI report
        cursor.execute("""
            SELECT report_id, diagnosis, original_mri, tumor_detected_image, created_at
            FROM patient_mri
            WHERE patient_id = %s
            ORDER BY created_at DESC
            LIMIT 1
        """, (patient_id,))
        report = cursor.fetchone()
        if not report:
            return "Report not found", 404

        pdf = FPDF()
        pdf.add_page()

        # Use smaller font sizes
        pdf.set_font("Arial", 'B', 14)
        pdf.cell(0, 10, "MRI REPORT", ln=True, align="C")

        pdf.set_font("Arial", '', 10)  # smaller font for details
        pdf.cell(0, 8, f"Name: {patient['name']}", ln=True)
        pdf.cell(0, 8, f"Age: {patient['age']}", ln=True)
        pdf.cell(0, 8, f"Gender: {patient['gender'] or 'N/A'}", ln=True)  # fallback in case null
        pdf.cell(0, 8, f"Email: {patient['email']}", ln=True)
        pdf.cell(0, 8, f"Diagnosis: {report['diagnosis']}", ln=True)
        pdf.cell(0, 8, f"Date: {report['created_at']}", ln=True)

        import tempfile
        if report['original_mri']:
            pdf.set_font("Arial", 'B', 12)
            pdf.cell(0, 10, "ORIGINAL MRI", ln=True)
            with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tmp:
                tmp.write(report['original_mri'])
                tmp.flush()
                pdf.image(tmp.name, w=70)  # smaller width to fit page

        if report['tumor_detected_image']:
            pdf.ln(3)  # smaller space
            pdf.set_font("Arial", 'B', 12)
            pdf.cell(0, 10, "DETECTED TUMOR", ln=True)
            with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tmp:
                tmp.write(report['tumor_detected_image'])
                tmp.flush()
                pdf.image(tmp.name, w=70)  # smaller width

        pdf_bytes = pdf.output(dest='S').encode('latin1')
        output = io.BytesIO(pdf_bytes)
        output.seek(0)
        return send_file(output, as_attachment=True,
                         download_name=f"mri_report_{report['report_id']}.pdf",
                         mimetype='application/pdf')
        

        
    finally:
        cursor.close()
        conn.close()
