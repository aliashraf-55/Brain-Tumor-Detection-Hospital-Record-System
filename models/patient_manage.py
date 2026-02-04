from flask import Blueprint, render_template, request, redirect, url_for
from db_connect import database
from mysql.connector import Error
from flask import Blueprint

patient_manage_bp = Blueprint('patient_manage', __name__)

@patient_manage_bp.route('/patients/edit/<int:patient_id>', methods=['GET', 'POST'])
def edit_patient(patient_id):
    conn = database.get_connection()
    if not conn:
        return render_template('error.html', message="DB connection error")

    try:
        cursor = conn.cursor(dictionary=True)

        if request.method == 'POST':
            name = request.form['name']
            age = request.form['age']
            gender = request.form['gender']
            email = request.form['email']

            cursor.execute("""
                UPDATE Patient 
                SET name=%s, age=%s, gender=%s, email=%s 
                WHERE patient_id=%s
            """, (name, age, gender, email, patient_id))
            conn.commit()
            return redirect(url_for('patient_manage.view_all_patients'))

        # GET request – fetch current patient info
        cursor.execute("SELECT * FROM Patient WHERE patient_id = %s", (patient_id,))
        patient = cursor.fetchone()

        if not patient:
            return render_template('error.html', message="Patient not found")

        return render_template("edit_patient.html", patient=patient)

    except Error as e:
        print(f"❌ Error editing patient: {e}")
        return render_template('error.html', message="Error editing patient")

    finally:
        cursor.close()
        conn.close()
