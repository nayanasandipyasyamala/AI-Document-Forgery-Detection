import os
import cv2
import torch
import random
import torch.nn as nn
import torch.optim as optim

from models.signature_siamese_model import SignatureSiamese


DATASET_PATH = "dataset/signatures/train"


def load_signature_folders():

    genuine_data = {}
    forged_data = {}

    for folder in os.listdir(DATASET_PATH):

        path = os.path.join(DATASET_PATH, folder)

        if "_forged" in folder:
            key = folder.replace("_forged", "")
            forged_data[key] = path
        else:
            genuine_data[folder] = path

    return genuine_data, forged_data


def load_images(folder):

    images = []

    for file in os.listdir(folder):
        img_path = os.path.join(folder, file)

        img = cv2.imread(img_path, 0)

        if img is None:
            continue

        img = cv2.resize(img, (128, 128))
        img = img / 255.0

        images.append(img)

    return images


def create_pairs(genuine_data, forged_data):

    pairs = []
    labels = []

    for person_id in genuine_data:

        genuine_imgs = load_images(genuine_data[person_id])

        # Genuine pairs (same person)
        for i in range(len(genuine_imgs) - 1):
            pairs.append([genuine_imgs[i], genuine_imgs[i + 1]])
            labels.append(1)

        # Forged pairs
        if person_id in forged_data:
            forged_imgs = load_images(forged_data[person_id])

            for i in range(len(forged_imgs)):
                g_img = random.choice(genuine_imgs)
                f_img = forged_imgs[i]

                pairs.append([g_img, f_img])
                labels.append(0)

    return pairs, labels


# Load data
genuine_data, forged_data = load_signature_folders()

pairs, labels = create_pairs(genuine_data, forged_data)

print("Total pairs:", len(pairs))


# Model
model = SignatureSiamese()
criterion = nn.BCELoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)


# Training
EPOCHS = 5

for epoch in range(EPOCHS):

    total_loss = 0

    for i in range(len(pairs)):

        img1, img2 = pairs[i]

        img1 = torch.tensor(img1).float().unsqueeze(0).unsqueeze(0)
        img2 = torch.tensor(img2).float().unsqueeze(0).unsqueeze(0)

        label = torch.tensor([labels[i]]).float()

        out1, out2 = model(img1, img2)

        distance = torch.nn.functional.pairwise_distance(out1, out2)
        similarity = 1 / (1 + distance)

        loss = criterion(similarity, label)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        total_loss += loss.item()

    print(f"Epoch {epoch+1}, Loss: {total_loss:.4f}")


# Save model
torch.save(model.state_dict(), "signature_model.pth")

print("Training completed!")