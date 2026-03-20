import cv2
import os


def load_image(image_path):
    image = cv2.imread(image_path)

    if image is None:
        raise ValueError(f"Image not found: {image_path}")

    return image


def resize_image(image, width=1024):
    h, w = image.shape[:2]

    scale = width / w
    new_height = int(h * scale)

    resized = cv2.resize(image, (width, new_height))

    return resized


def convert_to_gray(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


def save_image(image, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    cv2.imwrite(path, image)