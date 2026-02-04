from PIL import Image
import pytesseract

# New location
pytesseract.pytesseract.tesseract_cmd = r"D:\NSU\6TH SEMESTER\CSE327\project\Tesseract-OCR\tesseract.exe"

img = Image.open("aaa.jpg")
text = pytesseract.image_to_string(img)
print(text)




