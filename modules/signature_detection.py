import cv2
import numpy as np


class SignatureDetector:

    def detect_signature(self, image):

        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY_INV)

        contours, _ = cv2.findContours(
            thresh,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        h_img, w_img = gray.shape

        candidates = []

        for cnt in contours:

            x, y, w, h = cv2.boundingRect(cnt)

            area = w * h
            aspect_ratio = w / float(h + 1)

            # filtering rules
            if area > 2000 and area < 50000:

                # signature usually wide
                if aspect_ratio > 2:

                    # usually near bottom half
                    if y > h_img * 0.5:

                        candidates.append((x, y, w, h))

        return candidates


    def crop_signature(self, image, bbox):

        x, y, w, h = bbox

        return image[y:y+h, x:x+w]