from pipeline.forgery_pipeline import run_pipeline
import os
from sklearn.metrics import accuracy_score, f1_score

# paths
genuine_path = "dataset/synthetic_documents/test/genuine"
forged_path = "dataset/synthetic_documents/test/forged"

y_true = []
y_pred = []

# Genuine
for file in os.listdir(genuine_path):
    path = os.path.join(genuine_path, file)
    result, _ = run_pipeline(path)

    y_true.append(0)  # genuine
    y_pred.append(0 if result == "GENUINE" else 1)

# Forged
for file in os.listdir(forged_path):
    path = os.path.join(forged_path, file)
    result, _ = run_pipeline(path)

    y_true.append(1)  # forged
    y_pred.append(1 if result == "FORGED" else 0)

# Metrics
acc = accuracy_score(y_true, y_pred)
f1 = f1_score(y_true, y_pred)

print(f"Accuracy: {acc*100:.2f}%")
print(f"F1 Score: {f1:.2f}")