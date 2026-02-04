from flask import Blueprint, request, redirect, url_for, flash
from models.patient_model import PatientModel
from models.request_model import RequestModel

doctor_request_bp = Blueprint('doctor_request', __name__)

# Replace TEST_PATIENT_ID with session or actual ID in real app
TEST_PATIENT_ID = "labu@gmail.com"  # example

@doctor_request_bp.route('/request_doctor', methods=['POST'])
def request_doctor():
    patient_data = PatientModel.get_patient_details(TEST_PATIENT_ID)
    if not patient_data:
        flash("Patient not found.", "danger")
        return redirect(url_for('patient_dashboard'))

    request_type = request.form.get('type')  # assign or change
    success = RequestModel.submit_request(patient_data['patient']['patient_id'], request_type)

    if success:
        flash("Your request has been submitted successfully!", "success")
    else:
        flash("Failed to submit your request.", "danger")
    return redirect(url_for('patient_dashboard'))
