import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import cv2
from modules.signature_detection import SignatureDetector


IMAGE_PATH = "dataset/synthetic_docs/synthetic_0.png"


detector = SignatureDetector()

image = cv2.imread(IMAGE_PATH)

boxes = detector.detect_signature(image)

print("Detected Signature Candidates:", boxes)

if len(boxes) == 0:
    print("No signature detected")

else:

    # choose largest candidate
    best_box = max(boxes, key=lambda b: b[2]*b[3])

    x, y, w, h = best_box

    # draw rectangle on original document
    image_with_box = image.copy()
    cv2.rectangle(image_with_box, (x, y), (x+w, y+h), (0,255,0), 2)

    # crop signature
    signature = detector.crop_signature(image, best_box)

    # show results
    cv2.imshow("Detected Region in Document", image_with_box)
    cv2.imshow("Cropped Signature", signature)

    cv2.waitKey(0)
    cv2.destroyAllWindows()