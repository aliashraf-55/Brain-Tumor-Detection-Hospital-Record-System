from flask import Blueprint, render_template, request, redirect, url_for, flash
import mysql.connector
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

doctor_bp = Blueprint('doctor_assignment_bp', __name__)

# Database configuration from environment variables
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'database': os.getenv('DB_NAME', 'healthcare')
}

@doctor_bp.route('/assign-doctor/<int:patient_id>', methods=['GET', 'POST'])
def assign_doctor_page(patient_id):
    if request.method == 'POST':
        doctor_id = request.form.get('doctor_id')
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        cursor.execute("UPDATE Patient SET doctor_id = %s WHERE patient_id = %s", (doctor_id, patient_id))
        conn.commit()
        cursor.close()
        conn.close()
        flash('Doctor assigned successfully.', 'success')
        return redirect(url_for('login.patient_dashboard', patient_id=patient_id))

    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Doctor")
    doctors = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template('assign_doctor.html', doctors=doctors, patient_id=patient_id)


@doctor_bp.route('/change-doctor/<int:patient_id>', methods=['GET', 'POST'])
def change_doctor_page(patient_id):
    if request.method == 'POST':
        doctor_id = request.form.get('doctor_id')
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        cursor.execute("UPDATE Patient SET doctor_id = %s WHERE patient_id = %s", (doctor_id, patient_id))
        conn.commit()
        cursor.close()
        conn.close()
        flash('Doctor changed successfully.', 'success')
        return redirect(url_for('login.patient_dashboard', patient_id=patient_id))

    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT doctor_id FROM Patient WHERE patient_id = %s", (patient_id,))
    current = cursor.fetchone()
    current_id = current['doctor_id'] if current else None

    if current_id:
        cursor.execute("SELECT * FROM Doctor WHERE doctor_id != %s", (current_id,))
    else:
        cursor.execute("SELECT * FROM Doctor")
    doctors = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template('change_doctor.html', doctors=doctors, patient_id=patient_id)
