# 🧾 AI-Based Multi-Level Document Forgery Detection and Verification System

## 📌 Overview

This project presents an automated system to detect whether a document is **Genuine or Forged** using a combination of **Computer Vision, Digital Image Processing, and Machine Learning** techniques.

The system performs **multi-level verification**, including:

* Text extraction and consistency analysis
* Signature detection and verification
* Pixel-level forgery detection (ELA)

It is designed to assist in document authentication for applications such as **education, banking, and digital verification systems**.

---

## ⚙️ Features

* 📄 Document upload via web interface (Flask)
* 🔍 Multi-level forgery detection pipeline
* ✍️ Signature detection using contour-based methods
* 🧠 Signature verification using Siamese Neural Network (internal)
* 🧪 Pixel-level tampering detection using Error Level Analysis (ELA)
* 📝 OCR-based text extraction and consistency checks
* 📊 Evaluation using Accuracy and F1 Score

---

## 🧠 System Workflow

```
Input Document Image
        ↓
Preprocessing (resize, grayscale, denoise)
        ↓
OCR Extraction + Text Consistency Check
        ↓
Signature Detection + Verification
        ↓
Pixel Forgery Detection (ELA)
        ↓
Final Decision (GENUINE / FORGED)
```

---

## 📁 Project Structure

```
dipproject/

Root Files:
├── config.py
├── evaluate.py
├── web_app.py
├── requirements.txt
├── README.md

app/
└── main_app.py

pipeline/
└── forgery_pipeline.py

modules/
├── preprocessing.py
├── ocr_module.py
├── signature_detection.py
├── signature_verification.py
├── pixel_forgery_detection.py
├── document_consistency.py
├── field_detection.py
├── forgery_classifier.py
├── synthetic_data_generator.py

utils/
├── image_utils.py
├── signature_dataset.py
├── visualization_utils.py

experiments/
├── train_signature_model.py
├── test_pipeline.py
├── test_preprocessing.py
├── test_ocr.py
├── test_sign.py
├── test_signature_detection.py
├── test_signature_verification.py
├── test_pixel_forgery_detection.py
├── test_field_detection.py
├── test_tesseract_install.py

uploads/
├── sample uploaded images
```

---

## 🚀 How to Run

### 1️⃣ Install Dependencies

```bash
pip install opencv-python numpy pandas matplotlib scikit-learn pytesseract pillow torch torchvision tqdm
```

---

### 2️⃣ Run Web Application

```bash
python web_app.py
```

Then open:

```
http://127.0.0.1:5000
```

---

### 3️⃣ Evaluate Model Performance

```bash
python evaluate.py
```

---

## 📊 Evaluation Metrics

The system is evaluated using:

* **Accuracy**
* **F1 Score**

---

## 🔍 Key Techniques Used

### ✔ Preprocessing

* Grayscale conversion
* Noise removal
* Contrast enhancement

### ✔ OCR (Text Analysis)

* Extracts text using Tesseract
* Performs basic consistency checks

### ✔ Signature Detection & Verification

* Detects signature region using contour filtering
* Uses Siamese Neural Network for similarity comparison (internal)

### ✔ Pixel Forgery Detection

* Error Level Analysis (ELA)
* Contour-based tampering region detection

---

## 🔮 Future Improvements

* Integration of deep learning models (e.g., CNNs for forgery detection)
* Improved text consistency analysis using NLP
* Real-world dataset training
* Visualization of tampered regions
* Confidence scoring system
