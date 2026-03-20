import cv2
from utils.image_utils import load_image, resize_image, convert_to_gray


class ImagePreprocessor:

    def __init__(self):
        pass

    def remove_noise(self, gray_image):
        return cv2.GaussianBlur(gray_image, (5, 5), 0)

    def enhance_contrast(self, gray_image):
        return cv2.equalizeHist(gray_image)

    def binarize(self, image):
        binary = cv2.adaptiveThreshold(
            image,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY,
            11,
            2
        )

        return binary

    def preprocess(self, image_path):

        image = load_image(image_path)

        resized = resize_image(image)

        gray = convert_to_gray(resized)

        denoised = self.remove_noise(gray)

        enhanced = self.enhance_contrast(denoised)

        binary = self.binarize(enhanced)

        return {
            "original": image,
            "gray": gray,
            "processed": binary
        }