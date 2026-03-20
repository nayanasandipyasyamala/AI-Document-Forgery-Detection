import pytesseract
import cv2
import os

# --- SET TESSERACT PATH (IMPORTANT) ---
# Change this only if your installation path is different
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


class OCRExtractor:

    def __init__(self):
        """
        Initialize OCR extractor and verify Tesseract installation
        """
        if not os.path.exists(pytesseract.pytesseract.tesseract_cmd):
            raise FileNotFoundError(
                "Tesseract executable not found. Please check the installation path."
            )


    def extract_text(self, image):
        """
        Extract full text from the image using Tesseract OCR
        """
        config = r'--oem 3 --psm 6'
        text = pytesseract.image_to_string(image)

        return text


    def extract_word_boxes(self, image):
        """
        Extract word-level bounding boxes from the image
        """
        config = r'--oem 3 --psm 6'
        data = pytesseract.image_to_data(image, config=config, output_type=pytesseract.Output.DICT)
        words = []
        boxes = []

        n = len(data["text"])

        for i in range(n):

            word = data["text"][i].strip()

            if word != "":

                x = data["left"][i]
                y = data["top"][i]
                w = data["width"][i]
                h = data["height"][i]

                words.append(word)
                boxes.append((x, y, w, h))

        return words, boxes


    def run_ocr(self, image):
        """
        Run full OCR pipeline
        """
        text = self.extract_text(image)

        words, boxes = self.extract_word_boxes(image)

        return {
            "text": text,
            "words": words,
            "boxes": boxes
        }