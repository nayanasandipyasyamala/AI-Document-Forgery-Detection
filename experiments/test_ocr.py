import sys
import os

# allow importing project modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import cv2

from modules.preprocessing import ImagePreprocessor
from modules.ocr_module import OCRExtractor


IMAGE_PATH = "dataset/documents/test/images/82092117.png"


preprocessor = ImagePreprocessor()
ocr = OCRExtractor()

# Run preprocessing
result = preprocessor.preprocess(IMAGE_PATH)

processed_image = result["gray"]

# Run OCR
ocr_result = ocr.run_ocr(processed_image)


print("------ Extracted Text ------")
print(ocr_result["text"])

print("\n------ First 20 Words ------")

for word in ocr_result["words"][:20]:
    print(word)