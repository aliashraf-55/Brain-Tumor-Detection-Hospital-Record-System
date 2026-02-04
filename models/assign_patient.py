from flask import Blueprint, render_template, request, redirect, url_for
from db_connect import database
from mysql.connector import Error


assign_bp = Blueprint('assign', __name__)

@assign_bp.route('/assign_patient', methods=['GET', 'POST'])
def assign_patient():
    conn = database.get_connection()
    if not conn:
        return "DB connection error"

    try:
        cursor = conn.cursor(dictionary=True)

        if request.method == 'POST':
            patient_id = request.form['patient_id']
            doctor_id = request.form['doctor_id']
            cursor.execute("UPDATE Patient SET doctor_id = %s WHERE patient_id = %s", (doctor_id, patient_id))
            conn.commit()
            return redirect(url_for('assign.assign_patient'))

        # Fetch patients without doctor
        cursor.execute("SELECT * FROM Patient WHERE doctor_id IS NULL")
        patients = cursor.fetchall()

        # Fetch all doctors
        cursor.execute("SELECT doctor_id, name, specialization FROM Doctor")
        doctors = cursor.fetchall()

        return render_template("assign_patient.html", patients=patients, doctors=doctors)

    except Error as e:
        return f"Error: {e}"

    finally:
        cursor.close()
        conn.close()
