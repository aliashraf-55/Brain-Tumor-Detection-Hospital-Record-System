# ocr.py
from flask import Blueprint, render_template, request, redirect, url_for, jsonify
from PIL import Image
import pytesseract
import os
from models.pt_ocr_model import PtOcrModel

# Configure path to tesseract
pytesseract.pytesseract.tesseract_cmd = r"D:\NSU\6TH SEMESTER\CSE327\project\OCR_project\Tesseract-OCR\tesseract.exe"

# Setup folder
UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

class OCRRoutes:
    def __init__(self):
        self.blueprint = Blueprint("ocr", __name__)
        self.routes()

    def routes(self):
        @self.blueprint.route("/save_ocr_result", methods=["POST"])
        def save_ocr_result():
            patient_id = request.form.get("patient_id")
            ocr_text = request.form.get("ocr_text")
            
            if PtOcrModel.save_ocr_result(patient_id, ocr_text):
                return redirect(url_for('login.patient_dashboard'))
            
            else:
                return jsonify({"error": "Failed to save OCR result"}), 500

        # @self.blueprint.route("/upload", methods=["POST"])
        # def upload():
        #     image = request.files["image"]
        #     image_path = os.path.join(UPLOAD_FOLDER, image.filename)
        #     image.save(image_path)

        #     img = Image.open(image_path)
        #     text = pytesseract.image_to_string(img)

        #     return render_template("result.html", text=text)

        @self.blueprint.route("/ocr_page")
        def ocr_page():
            return render_template("ocr_upload.html")
        
        from flask import session

        @self.blueprint.route("/upload", methods=["POST"])
        def upload():
            image = request.files["image"]
            image_path = os.path.join(UPLOAD_FOLDER, image.filename)
            image.save(image_path)

            img = Image.open(image_path)
            text = pytesseract.image_to_string(img)

            patient_id = session.get("patient_id")  # ✅ Grab from session

            return render_template("result.html", text=text, patient_id=patient_id)

