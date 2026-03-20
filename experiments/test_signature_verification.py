import cv2
from modules.signature_verification import SignatureVerifier

print("Testing started")

verifier = SignatureVerifier(model_path="signature_model.pth")

img1 = cv2.imread(r"C:\dipproject\signatures\test\049\01_049.png")
img2 = cv2.imread(r"C:\dipproject\signatures\test\049\02_049.png")

print("Images loaded:", img1 is not None, img2 is not None)

if img1 is None or img2 is None:
    print("ERROR: Images not found")
else:
    score = verifier.verify(img1, img2)
    print("Similarity Score:", score)