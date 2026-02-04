from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
# from db_connect import database
from db_connect import database
from mysql.connector import Error
doctor_bp = Blueprint('doctor_bp', __name__, url_prefix='/doctor')

# ✅ Show all doctors in a table with edit/delete buttons
@doctor_bp.route('/manage')
def manage_doctor():
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT doctor_id, name, email, degree, specialization FROM doctor")
    doctors = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('manage_doctor.html', doctors=doctors)


# ✅ Update doctor info
@doctor_bp.route('/update/<int:doctor_id>', methods=['GET', 'POST'])
def update_doctor(doctor_id):
    conn = database.get_connection()
    cursor = conn.cursor()

    if request.method == 'POST':
       
        email = request.form['email']
        degree = request.form['degree']
        specialization = request.form['specialization']

        try:
            cursor.execute("""
                UPDATE doctor
                SET email=%s, degree=%s, specialization=%s
                WHERE doctor_id=%s
            """, ( email, degree, specialization, doctor_id))
            conn.commit()
            flash("✅ Doctor updated successfully!", "success")
            return redirect(url_for('doctor_bp.update_success', doctor_id=doctor_id))
        except Exception as e:
            print("Update Error:", e)
            flash("❌ Failed to update doctor.", "error")

    # GET request: fetch doctor info for form
    cursor.execute("SELECT name, email, degree, specialization FROM doctor WHERE doctor_id=%s", (doctor_id,))
    doctor = cursor.fetchone()
    cursor.close()
    conn.close()

    if doctor:
        return render_template('doctor_update.html', doctor_id=doctor_id, doctor=doctor)
    else:
        flash("Doctor not found.", "error")
        return redirect(url_for('doctor_bp.manage_doctor'))


# ✅ Update success page
@doctor_bp.route('/update-success/<int:doctor_id>')
def update_success(doctor_id):
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT doctor_id, name, email, degree, specialization FROM doctor WHERE doctor_id=%s", (doctor_id,))
    doctor = cursor.fetchone()
    cursor.close()
    conn.close()

    if doctor:
        return render_template('doctor_success.html', doctor=doctor)
    else:
        flash("Doctor not found.", "error")
        return redirect(url_for('doctor_bp.manage_doctor'))


# ✅ Delete doctor (POST only)
@doctor_bp.route('/delete/<int:doctor_id>', methods=['POST'])
def delete_doctor_by_id(doctor_id):
    try:
        conn = database.get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM doctor WHERE doctor_id=%s", (doctor_id,))
        conn.commit()
        flash("✅ Doctor deleted successfully!", "success")
    except Exception as e:
        print("Delete Error:", e)
        flash("❌ Failed to delete doctor.", "error")
    finally:
        cursor.close()
        conn.close()

    return redirect(url_for('doctor_bp.manage_doctor'))


# ✅ Get doctor data (optional for JS/AJAX)
@doctor_bp.route('/get_doctor_info/<int:doctor_id>')
def get_doctor_info(doctor_id):
    try:
        conn = database.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT name, email, degree, specialization FROM doctor WHERE doctor_id = %s", (doctor_id,))
        doctor = cursor.fetchone()
        cursor.close()
        conn.close()

        if doctor:
            return jsonify({
                'name': doctor[0],
                'email': doctor[1],
                'degree': doctor[2],
                'specialization': doctor[3]
            })
        else:
            return jsonify({'error': 'Doctor not found'}), 404
    except Exception as e:
        print("Fetch Error:", e)
        return jsonify({'error': 'Database error'}), 500
