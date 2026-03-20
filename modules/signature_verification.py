import torch
import cv2
from models.signature_siamese_model import SignatureSiamese


class SignatureVerifier:

    def __init__(self, model_path=None):

        self.model = SignatureSiamese()

        if model_path is not None:
            self.model.load_state_dict(
                torch.load(model_path, map_location=torch.device('cpu'))
            )

        self.model.eval()


    def preprocess_signature(self, image):

        if image is None:
            return None   # ⚠️ FIX: do NOT crash

        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        resized = cv2.resize(gray, (128, 128))
        normalized = resized / 255.0

        tensor = torch.tensor(normalized).float().unsqueeze(0).unsqueeze(0)

        return tensor


    def verify(self, reference_signature, test_signature):

        # ⚠️ FIX: handle missing reference
        if reference_signature is None or test_signature is None:
            return None

        ref = self.preprocess_signature(reference_signature)
        test = self.preprocess_signature(test_signature)

        if ref is None or test is None:
            return None

        with torch.no_grad():
            out1, out2 = self.model(ref, test)

        distance = torch.nn.functional.pairwise_distance(out1, out2)

        similarity = float(1 / (1 + distance))

        return similarity