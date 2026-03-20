import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

print("Tesseract Path:", pytesseract.pytesseract.tesseract_cmd)

print("Tesseract Version:")
print(pytesseract.get_tesseract_version())