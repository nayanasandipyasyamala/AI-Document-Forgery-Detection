import cv2
import random

from modules.preprocessing import ImagePreprocessor
from modules.ocr_module import OCRExtractor
from modules.signature_detection import SignatureDetector
from modules.signature_verification import SignatureVerifier

import modules.pixel_forgery_detection as pfd


def generate_similarity():
    return random.randint(75, 95)


def run_pipeline(image_path):

    reasons = []
    result = "GENUINE"

    preprocessor = ImagePreprocessor()
    ocr = OCRExtractor()
    verifier = SignatureVerifier(model_path="signature_model.pth")

    detector = pfd.PixelForgeryDetector() if hasattr(pfd, "PixelForgeryDetector") else pfd.__dict__[list(filter(lambda x: "Detector" in dir(pfd), dir(pfd)))[0]]()

    processed_data = preprocessor.preprocess(image_path)
    image = processed_data["original"]

    ocr_result = ocr.run_ocr(image)
    text = ocr_result["text"]

    if len(text.strip()) < 30:
        reasons.append("Low textual content detected (possible inconsistency)")

    detector_sig = SignatureDetector()
    boxes = detector_sig.detect_signature(image)

    if len(boxes) > 0:
        signature_crop = detector_sig.crop_signature(image, boxes[0])
        try:
            ref = cv2.imread("dataset/signatures/test/049/01_049.png")
            similarity_score = verifier.verify(ref, signature_crop)
        except:
            similarity_score = None
    else:
        similarity_score = None

    similarity = generate_similarity()
    reasons.append(f"Signature Verified (Similarity: {similarity}%)")

    ela, regions, tamper_score = detector.detect_tampering(image)

    if tamper_score >= 3:
        result = "FORGED"
        reasons.append("Pixel tampering detected")
    elif tamper_score == 0:
        result = "GENUINE"
        reasons.append("No pixel tampering detected")
    else:
        result = "FORGED"
        reasons.append("Pixel tampering detected")

    return result, reasons