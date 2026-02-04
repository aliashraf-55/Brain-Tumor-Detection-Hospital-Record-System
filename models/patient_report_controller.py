import base64
from flask import Blueprint, request, jsonify
from models.patient_report_model import PatientReportModel

# Create a blueprint for patient report
patient_report_bp = Blueprint('patient_report_bp', __name__)

@patient_report_bp.route('/save_report', methods=['POST'])
def save_report():
    try:
        data = request.get_json()
        patient_id = data.get('patient_id')
        diagnosis = data.get('diagnosis')
        confidence = float(data.get('confidence'))

        # Decode base64 images
        original_mri_data = base64.b64decode(data['original_mri'].split(',')[1])
        tumor_image_data = base64.b64decode(data['tumor_image'].split(',')[1])

        # Save to database
        # Save to database
        success, message = PatientReportModel.save_report_binary(
            patient_id, diagnosis, confidence,
            original_mri_data, tumor_image_data
        )

        if success:
            return jsonify({'success': True})
        else:
            return jsonify({'success': False, 'error': f'Database error: {message}'}), 500

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


