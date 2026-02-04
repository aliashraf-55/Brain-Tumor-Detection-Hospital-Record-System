from flask import Blueprint, render_template, request
# from db_connect import database
from controllers.insertcontroller import insert_patient, insert_doctor
from db_connect import database
from mysql.connector import Error

register_bp = Blueprint('register', __name__)

@register_bp.route('/register')
def register_page():
    return render_template('insert.html')

# ✅ Paste this function below
@register_bp.route('/register_patient', methods=['POST'])
def register_patient_route():
    print("Form received:")

    print("Name:", request.form['fullname'])
    print("Age:", request.form['age'])
    print("Email:", request.form['email'])
    # Debug: print("Password received")  # Removed for security

    insert_patient(
        name=request.form['fullname'],
        age=request.form['age'],
        email=request.form['email'],
        password=request.form['password']
    )
    return render_template("index.html")


@register_bp.route('/register_doctor', methods=['POST'])
def register_doctor_route():
    insert_doctor(
        name=request.form['fullname'],
        email=request.form['email'],
        degree=request.form['degree'],
        specialization=request.form['specialization'],
        password=request.form['password']
    )
    return render_template("index.html")