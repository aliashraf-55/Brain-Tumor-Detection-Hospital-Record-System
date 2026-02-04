from flask import Flask, render_template, request
from PIL import Image
import pytesseract
import os

# Set path to tesseract (change this if needed)
pytesseract.pytesseract.tesseract_cmd = r"D:\NSU\6TH SEMESTER\CSE327\project\OCR_project\Tesseract-OCR\tesseract.exe"


app = Flask(__name__)

# Optional: folder to save uploads
UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    image = request.files["image"]
    image_path = os.path.join(UPLOAD_FOLDER, image.filename)
    image.save(image_path)

    # OCR processing
    img = Image.open(image_path)
    text = pytesseract.image_to_string(img)

    return render_template("result.html", text=text)

if __name__ == "__main__":
    app.run(debug=True)
