from flask import Blueprint, render_template, request, redirect, url_for, flash
# from db_connect import database
from db_connect import database
from mysql.connector import Error
patient_bp = Blueprint('patient_bp', __name__, url_prefix='/patient')


# ✅ Show all patients
@patient_bp.route('/manage')
def manage_patient():
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT patient_id, name, email, doctor_id FROM patient
    """)
    patients = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('manage_patient.html', patients=patients)


# ✅ Update patient (only email and doctor_id)
@patient_bp.route('/update/<int:patient_id>', methods=['GET', 'POST'])
def update_patient(patient_id):
    conn = database.get_connection()
    cursor = conn.cursor()

    if request.method == 'POST':
        email = request.form['email']
        doctor_id = request.form['doctor_id']

        try:
            cursor.execute("""
                UPDATE patient
                SET email=%s, doctor_id=%s
                WHERE patient_id=%s
            """, (email, doctor_id, patient_id))
            conn.commit()
            flash("✅ Patient updated successfully!", "success")
            return redirect(url_for('patient_bp.update_success', patient_id=patient_id))
        except Exception as e:
            print("Update Error:", e)
            flash("❌ Failed to update patient.", "error")

    # GET: load patient info
    cursor.execute("SELECT name, email, doctor_id FROM patient WHERE patient_id=%s", (patient_id,))
    patient = cursor.fetchone()
    cursor.close()
    conn.close()

    if patient:
        return render_template('patient_update.html', patient_id=patient_id, patient=patient)
    else:
        flash("Patient not found.", "error")
        return redirect(url_for('patient_bp.manage_patient'))


# ✅ Success page
@patient_bp.route('/update-success/<int:patient_id>')
def update_success(patient_id):
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT patient_id, name, email, doctor_id FROM patient WHERE patient_id=%s", (patient_id,))
    patient = cursor.fetchone()
    cursor.close()
    conn.close()

    if patient:
        return render_template('patient_success.html', patient=patient)
    else:
        flash("Patient not found.", "error")
        return redirect(url_for('patient_bp.manage_patient'))


# # ✅ Delete patient
# @patient_bp.route('/delete/<int:patient_id>', methods=['POST'])
# def delete_patient(patient_id):
#     try:
#         conn = database.get_connection()
#         cursor = conn.cursor()
#         cursor.execute("DELETE FROM patient WHERE patient_id=%s", (patient_id,))
#         conn.commit()
#         flash("✅ Patient deleted successfully!", "success")
#     except Exception as e:
#         print("Delete Error:", e)
#         flash("❌ Failed to delete patient.", "error")
#     finally:
#         cursor.close()
#         conn.close()

#     return redirect(url_for('patient_bp.manage_patient'))

@patient_bp.route('/delete/<int:patient_id>', methods=['POST'])
def delete_patient(patient_id):
    try:
        print("Deleting patient_id:", patient_id)
        conn = database.get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM patient WHERE patient_id=%s", (patient_id,))
        conn.commit()
        print("Rows affected:", cursor.rowcount)
        flash("✅ Patient deleted successfully!", "success")
    except Exception as e:
        import traceback
        traceback.print_exc()
        flash(f"❌ Failed to delete patient. Error: {e}", "error")
    finally:
        cursor.close()
        conn.close()

    return redirect(url_for('patient_bp.manage_patient'))
