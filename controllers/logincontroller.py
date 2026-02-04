from flask import Blueprint, render_template, request, redirect, url_for, flash, session
# from db_connect import database
import mysql.connector
from db_connect import database
from mysql.connector import Error
from models.patient_model import PatientModel
from models.OCR import OCRRoutes 
from models.chatbot import chatbot_bp
from models.doctor_model import DoctorModel
from models.doctor_patient_view import doctor_patient_view_bp  



from models.doctor_request import doctor_request_bp
from models.doctor_routes import doctor_bp



# Use a meaningful name for the blueprint, not 'register'
login_bp = Blueprint('login', __name__)

@login_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        conn = database.get_connection()
        cursor = conn.cursor(dictionary=True)

        # Check in Admin table
        cursor.execute("SELECT * FROM admin WHERE email=%s AND password=%s", (email, password))
        admin = cursor.fetchone()
        if admin:
            session['user'] = admin['name']  # Assuming 'name' column exists
            session['admin_id'] = admin['admin_id']  # Or 'AdminID', match your DB column
            session['role'] = 'admin'
            return redirect(url_for('login.admin_dashboard'))

        # Check in Doctor table
        cursor.execute("SELECT * FROM doctor WHERE email=%s AND password=%s", (email, password))
        doctor = cursor.fetchone()
        if doctor:
            session['user'] = doctor['email']  # Assuming 'name' column exists
            session['doctor_id'] = doctor['doctor_id']  # If needed
            session['role'] = 'doctor'
            return redirect(url_for('login.doctor_dashboard'))

        # Check in Patient table
        cursor.execute("SELECT * FROM patient WHERE email=%s AND password=%s", (email, password))
        patient = cursor.fetchone()
        if patient:
            session['user'] = patient['email']  # Assuming 'name' column exists
            session['patient_id'] = patient['patient_id']  # If needed
            session['role'] = 'patient'
            return redirect(url_for('login.patient_dashboard'))

        # If no match found
        flash("❌ Invalid email or password!", "error")
        return redirect(url_for('login.login'))

    return render_template("login.html")





@login_bp.route('/admin')
def admin_dashboard():
    if session.get('role') != 'admin':
        return redirect(url_for('login.login'))
    return render_template("admin_dashboard.html", user=session['user'])


@login_bp.route('/doctor_dashboard')
def doctor_dashboard():
    test_email = session['user']
    doctor_data = DoctorModel.get_doctor_details(test_email)
    
    if not doctor_data:
        return render_template("error.html", message="Doctor not found"), 404

    return render_template("doctor_dashboard.html", data=doctor_data)


login_bp.register_blueprint(doctor_patient_view_bp)







@login_bp.route('/patient_dashboard')
def patient_dashboard():
    TEST_PATIENT_ID=session['user']
    patient_data = PatientModel.get_patient_details(TEST_PATIENT_ID)
    print (TEST_PATIENT_ID)
    if not patient_data:
        return render_template('error.html', message="Patient not found"), 404
    
    return render_template('patient_dashboard.html', data=patient_data)



# Register blueprint
# login_bp.register_blueprint(doctor_patient_view_bp)

# login_bp.register_blueprint(patient_manage_bp)




@login_bp.route('/ocr_model')
def ocr_model():
    return render_template("ocr_model.html")


@login_bp.route('/chatbot')
def chatbot_page():
    return render_template('chat.html')


# Register OCR blueprint
ocr_routes = OCRRoutes()
login_bp.register_blueprint(ocr_routes.blueprint)

login_bp.register_blueprint(chatbot_bp)



login_bp.register_blueprint(doctor_request_bp)
login_bp.register_blueprint(doctor_bp)
