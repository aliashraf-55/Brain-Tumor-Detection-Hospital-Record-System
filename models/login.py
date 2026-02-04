from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from db_connect import get_db_connection

login_bp = Blueprint('login_bp', __name__)

@login_bp.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        # Admin login
        cursor.execute("SELECT * FROM admin WHERE email=%s AND password=%s", (email, password))
        admin = cursor.fetchone()
        if admin:
            session['user'] = admin['email']
            session['role'] = 'admin'
            return redirect(url_for('admin_dashboard'))

        # Doctor login
        cursor.execute("SELECT * FROM doctor WHERE email=%s AND password=%s", (email, password))
        doctor = cursor.fetchone()
        if doctor:
            session['user'] = doctor['email']
            session['role'] = 'doctor'
            return redirect(url_for('doctor_dashboard'))

        # Patient login
        cursor.execute("SELECT * FROM patient WHERE email=%s AND password=%s", (email, password))
        patient = cursor.fetchone()
        if patient:
            session['user'] = patient['email']
            session['role'] = 'patient'
            return redirect(url_for('patient_dashboard'))

        flash("❌ Invalid email or password!", "error")
        return redirect(url_for('login_bp.login'))

    return render_template("login.html")







