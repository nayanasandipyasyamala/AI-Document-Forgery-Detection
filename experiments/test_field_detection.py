import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from modules.field_detection import FieldDetector


ANNOTATION_PATH = "dataset/documents/test/annotations/82092117.json"


detector = FieldDetector()

form_data = detector.load_annotations(ANNOTATION_PATH)

fields = detector.extract_fields(form_data)


print("\nDetected Fields")
print("----------------")

for k, v in fields.items():
    print(f"{k} : {v}")