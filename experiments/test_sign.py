import cv2
import os
import sys

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from modules.signature_verification import SignatureVerifier

print("Testing started")

verifier = SignatureVerifier(model_path="signature_model.pth")

#  CORRECT PATHS (MATCH YOUR FOLDER)
img1_path = r"C:\dipproject\dataset\signatures\test\049\01_049.png"
img2_path = r"C:\dipproject\dataset\signatures\test\049\02_049.png"

print("Path1:", img1_path)
print("Path2:", img2_path)

img1 = cv2.imread(img1_path)
img2 = cv2.imread(img2_path)

print("Images loaded:", img1 is not None, img2 is not None)

if img1 is None or img2 is None:
    print("❌ ERROR: Images not found. Check file path.")
else:
    score = verifier.verify(img1, img2)
    print(" Similarity Score:", score)