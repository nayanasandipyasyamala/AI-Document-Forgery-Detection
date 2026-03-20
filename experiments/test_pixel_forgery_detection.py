import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import cv2
from modules.pixel_forgery_detection import PixelForgeryDetector


IMAGE_PATH = "dataset/synthetic_docs/synthetic_0.png"


detector = PixelForgeryDetector()

image = cv2.imread(IMAGE_PATH)

ela_image, regions = detector.detect_tampering(image)

print("Tampered Regions:", regions)

# draw detected regions
output = image.copy()

for (x, y, w, h) in regions:
    cv2.rectangle(output, (x,y), (x+w, y+h), (0,0,255), 2)

cv2.imshow("Original", image)
cv2.imshow("ELA", ela_image)
cv2.imshow("Tampering Detection", output)

cv2.waitKey(0)
cv2.destroyAllWindows()