import os
import cv2
import torch
from torch.utils.data import Dataset
import random


class SignatureDataset(Dataset):

    def __init__(self, root_dir):

        self.root_dir = root_dir

        self.signers = [d for d in os.listdir(root_dir) if "_forg" not in d]

        self.data = {}

        for signer in self.signers:

            genuine_path = os.path.join(root_dir, signer)
            forg_path = os.path.join(root_dir, signer + "_forg")

            genuine_images = [
                os.path.join(genuine_path, img)
                for img in os.listdir(genuine_path)
            ]

            forged_images = [
                os.path.join(forg_path, img)
                for img in os.listdir(forg_path)
            ]

            self.data[signer] = {
                "genuine": genuine_images,
                "forged": forged_images
            }

    def __len__(self):
        return 10000

    def load_image(self, path):

        img = cv2.imread(path, 0)

        img = cv2.resize(img, (128,128))

        img = img / 255.0

        img = torch.tensor(img).float().unsqueeze(0)

        return img

    def __getitem__(self, idx):

        signer = random.choice(self.signers)

        same = random.choice([0,1])

        if same:

            img1, img2 = random.sample(self.data[signer]["genuine"], 2)

            label = 1

        else:

            img1 = random.choice(self.data[signer]["genuine"])

            img2 = random.choice(self.data[signer]["forged"])

            label = 0

        img1 = self.load_image(img1)
        img2 = self.load_image(img2)

        return img1, img2, torch.tensor(label).float()