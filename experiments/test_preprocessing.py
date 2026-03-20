import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import cv2
from modules.preprocessing import ImagePreprocessor
from utils.image_utils import save_image

IMAGE_PATH = "dataset/documents/test/images/82092117.png"

preprocessor = ImagePreprocessor()

result = preprocessor.preprocess(IMAGE_PATH)

original = result["original"]
gray = result["gray"]
processed = result["processed"]

cv2.imshow("Original", original)
cv2.imshow("Grayscale", gray)
cv2.imshow("Processed", processed)

cv2.waitKey(0)
cv2.destroyAllWindows()

save_image(gray, "outputs/preprocessing/gray_sample.jpg")
save_image(processed, "outputs/preprocessing/processed_sample.jpg")

print("Preprocessing completed successfully.")