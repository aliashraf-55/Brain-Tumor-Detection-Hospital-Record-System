from flask import Blueprint, request, jsonify
import mysql.connector
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

chatbot_bp = Blueprint('chatbot', __name__)

# Database configuration from environment variables
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'database': os.getenv('DB_NAME', 'healthcare')
}

# Symptom to specialization mapping
SYMPTOM_MAP = {
    "headache": "Neurologist",
    "fever": "General Physician",
    "chest pain": "Cardiologist",
    "skin rash": "Dermatologist",
    "eye pain": "Ophthalmologist",
    "toothache": "Dentist",
    "diabetes": "Endocrinologist",
    "joint pain": "Orthopedic",
    "cold": "General Physician",
    "stomach pain": "Gastroenterologist"
}

@chatbot_bp.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get('message', '').lower()
    specialization = "General Physician"

    for keyword, spec in SYMPTOM_MAP.items():
        if keyword in user_input:
            specialization = spec
            break

    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT doctor_id, name, degree, specialization FROM Doctor WHERE specialization = %s", (specialization,))
        doctors = cursor.fetchall()
        cursor.close()
        conn.close()

        return jsonify({"specialization": specialization, "doctors": doctors})
    except Exception as e:
        return jsonify({"error": str(e)}), 500