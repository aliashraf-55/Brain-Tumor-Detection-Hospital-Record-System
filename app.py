from flask import Flask, render_template
from models.patient_model import PatientModel
from models.OCR import OCRRoutes 
from models.doctor_model import DoctorModel
from models.doctor_patient_view import doctor_patient_view_bp  
from models.patient_manage import patient_manage_bp
from models.chatbot import chatbot_bp
from models.doctor_request import doctor_request_bp
from models.doctor_routes import doctor_bp as doctor_assign_bp
from flask import session
from models.patient_report_controller import patient_report_bp
from controllers.register_controller import register_bp
from controllers.logincontroller import login_bp
from controllers.admin_controller import admin_bp
from controllers.patient_controller import patient_bp
from controllers.doctor_controller import doctor_bp
from flask import Flask, request, jsonify, render_template
from werkzeug.utils import secure_filename
import torch
from torchvision import transforms
import tensorflow as tf
from PIL import Image
import numpy as np
import io
import base64
import cv2
from model import tumor_model
from datetime import datetime
from ml_model import MultiTaskModelWrapper  # Import the wrapper
from flask import Flask
from models.patient_mri_reports import patient_mri_reports_bp
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'supersecretkey')

app.register_blueprint(admin_bp, url_prefix='/admin')
app.register_blueprint(patient_bp, url_prefix='/patient')
app.register_blueprint(doctor_bp) # Prefix is defined in the blueprint
app.register_blueprint(doctor_assign_bp)

@app.route('/')
def home():
    return render_template('index.html')  # initial landing

app.register_blueprint(register_bp)
app.register_blueprint(login_bp, url_prefix='/')


# Model paths
CLASSIFICATION_MODEL_PATH = 'models\\tumor_model_statedict_f.pth'
SEGMENTATION_MODEL_PATH = 'models\\unet_model.h5'

# Try to initialize model wrapper with error handling
try:
    model_wrapper = MultiTaskModelWrapper()
    print("✅ Model wrapper initialized successfully")
except Exception as e:
    print(f"❌ Error initializing model wrapper: {e}")
    model_wrapper = None


@app.route('/mriscan')
def mri_scan_page():
    return render_template('mri.html')  



@app.route('/predict', methods=['POST'])
def predict():
    if model_wrapper is None:
        return jsonify({'error': 'Models not loaded properly - please check server logs'})
    
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'})
    
    file = request.files['file']
    patient_id = request.form.get('patient_id', '')
    
    if file.filename == '':
        return jsonify({'error': 'No selected file'})
    if not patient_id:
        return jsonify({'error': 'Patient ID is required'})
    
    try:
        image = Image.open(file.stream).convert('RGB')
        input_image_base64, mask_image_base64, class_label, probability = model_wrapper.predict(image)
        
        return jsonify({
            'input_image': input_image_base64,
            'mask_image': mask_image_base64,
            'class_label': class_label,
            'probability': probability,
            'patient_id': patient_id,
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

    except Exception as e:
        return jsonify({'error': f'Prediction error: {str(e)}'})

# Register the patient report blueprint
app.register_blueprint(patient_report_bp)

app.register_blueprint(patient_mri_reports_bp)


if __name__ == '__main__':
    app.run(debug=True)