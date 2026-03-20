import cv2
import numpy as np


class PixelForgeryDetector:

    def __init__(self):
        pass

    def perform_ela(self, image):

        temp_filename = "temp_ela.jpg"

        cv2.imwrite(temp_filename, image, [cv2.IMWRITE_JPEG_QUALITY, 90])

        recompressed = cv2.imread(temp_filename)

        ela_image = cv2.absdiff(image, recompressed)

        ela_image = ela_image * 10
        ela_image = np.clip(ela_image, 0, 255).astype(np.uint8)

        return ela_image


    def detect_tampering(self, image):

        ela = self.perform_ela(image)

        gray = cv2.cvtColor(ela, cv2.COLOR_BGR2GRAY)

        _, thresh = cv2.threshold(gray, 30, 255, cv2.THRESH_BINARY)

        contours, _ = cv2.findContours(
            thresh,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        tampered_regions = []

        for cnt in contours:
            x, y, w, h = cv2.boundingRect(cnt)
            area = w * h

            if area > 350:
                tampered_regions.append((x, y, w, h))

        tamper_score = len(tampered_regions)

        return ela, tampered_regions, tamper_score