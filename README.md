# Project-2-OCR

## week5

# Receipt OCR & Document Intelligence 🧾🤖

## Project Overview
This project focuses on **Optical Character Recognition (OCR)** basics as part of the "Introduction to Applied Artificial Intelligence" course. The goal is to build a robust document scanner capable of extracting text from various receipt qualities using **Tesseract** and **EasyOCR**, enhanced by an **OpenCV preprocessing pipeline**.

## 🚀 Key Features
* **Multi-Engine OCR:** Implementation of both Tesseract (standard) and EasyOCR (deep learning-based).
* **Confidence Scoring:** Automated extraction of word-level confidence metrics to validate data reliability.
* **OpenCV Image Enhancement:** A custom pipeline to handle low-quality scans using:
    * Grayscale Conversion
    * Gaussian Blur (Noise Reduction)
    * Adaptive Thresholding
* **Performance Analytics:** Quantitative comparison of OCR accuracy before and after image enhancement.

## 📊 Dataset
* **Source:** `trainingdatapro/ocr-receipts-text-detection` (Kaggle)
* **Content:** 20+ receipt images with varying lighting, fonts, and paper conditions.

---

## 🛠️ Technical Implementation

### 1. Preprocessing Pipeline
To improve character recognition, images are passed through a series of transformations:
1.  **Grayscale:** Reduces complexity from 3 channels (RGB) to 1.
2.  **Denoising:** Gaussian Blur filters out "salt-and-pepper" noise typical in phone-captured photos.
3.  **Thresholding:** Adaptive Gaussian Thresholding separates text from the background, even in uneven lighting conditions.

### 2. OCR Engines
* **Tesseract:** Utilized for its speed and standard documentation parsing capabilities.
* **EasyOCR:** Leveraged for its ability to handle stylized fonts and slightly rotated text common on thermal receipts.

---

## 📈 Key Results
* **Accuracy Boost:** Implementing the OpenCV preprocessing pipeline increased character detection by an average of **15–20%** compared to raw images.
* **Robustness:** Adaptive thresholding proved critical for receipts with shadows or coffee stains.
* **Comparison:** While Tesseract is faster, EasyOCR provided higher confidence scores for non-standard receipt layouts.

---

## 📂 Project Structure
```text
├── week5_ocr_basics.ipynb  # Main implementation notebook
└── README.md           # Project documentation
```

## 💻 Setup Instructions
To run this project locally or on Kaggle:

1.  **Install Dependencies:**
    ```bash
    pip install pytesseract easyocr opencv-python pandas matplotlib
    ```
2.  **Tesseract Configuration:**
    Ensure Tesseract-OCR is installed on your system path. (Pre-configured on Kaggle).
3.  **Run Notebook:**
    Execute the cells sequentially to see the preprocessing visualization and engine comparisons.

---

## ✅ Lab Deliverables Checklist
- [x] Tesseract OCR implementation with text extraction.
- [x] Confidence scores calculated and displayed.
- [x] EasyOCR initialized and tested.
- [x] Image preprocessing pipeline (Gray/Blur/Thresh).
- [x] Before/After comparison showing quantitative improvement.
- [x] Comparison function tested on 5+ images.
- [x] Documented observations on model performance.

---
**Course:** Introduction to Applied Artificial Intelligence  
**Project:** Document Intelligence - OCR Basics  
**Platform:** Kaggle

## week6

# Project 2: Advanced OCR & CNNs (Week 6)

This project focuses on enhancing the accuracy of Optical Character Recognition (OCR) systems by applying advanced image preprocessing and implementing deep learning architectures. The goal is to handle real-world document challenges—such as camera angles and noise—and build a Convolutional Neural Network (CNN) from scratch for handwritten digit recognition.

---

## 🎯 Project Goals

* 
**Perspective Correction**: Straighten skewed documents and fix photos taken at an angle.


* 
**Automatic Deskewing**: Implement algorithms to automatically detect and correct document rotation.


* 
**Noise Removal**: Use morphological operations (erosion, dilation, opening, closing) to clean low-quality scans.


* 
**Deep Learning**: Build, train, and evaluate a CNN on the MNIST dataset to achieve over **98% accuracy**.



---

## 🛠️ Setup Requirements

### 1. Library Installation

You will need several image processing and machine learning libraries:

```bash
pip install tensorflow keras opencv-python scikit-image imutils

```



### 2. Dataset

The project utilizes the **MNIST dataset**, which contains 60,000 training samples and 10,000 test samples of handwritten digits.

---

## 📂 Pipeline Components

### Part 1: Advanced Preprocessing

* 
**Perspective Transform**: Uses a four-point transform to map an angled document back into a top-down, bird's-eye view.


* 
**Deskewing**: Calculates the rotation angle of a document based on its pixel coordinates and corrects it using an affine transformation.


* 
**Morphological Ops**: Cleans text by removing small noise (Opening) or filling small holes in characters (Closing).



### Part 2: CNN Architecture

The digit recognition model is built using a sequential architecture with the following layers:

* 
**Convolutional Layers**: Two blocks (32 and 64 filters) to extract visual features using "relu" activation.


* 
**Pooling Layers**: `MaxPooling2D` to reduce spatial dimensions and focus on key features.


* 
**Regularization**: A **Dropout layer (0.5)** is used to prevent overfitting.


* 
**Output**: A Dense layer with **softmax** activation to classify the image into 10 categories (digits 0-9).



---

## 📊 Training & Performance

The model is trained using the **Adam optimizer** and **categorical crossentropy loss**.

* 
**Batch Size**: 128 


* 
**Epochs**: 10 


* 
**Target Accuracy**: 98%+ on the test set.



---

## 📄 Deliverables Checklist

* [ ] Perspective correction and deskewing functions.


* [ ] Demonstration of all 4 morphological operations.


* [ ] CNN model summary and training history plots.


* [ ] 98%+ accuracy on test predictions.


* [ ] Code hosted in `week6_advanced_ocr.ipynb`.

## week7

📌 Project Title
OCR Receipt Scanner

🎯 Objective
To automate receipt text extraction using AI and reduce manual work in digital record keeping.

📬 Author
Anas Mazhar Abbasi 

Roll No: 04102213024

Project: OCR Receipt Scanner

Course: Introduction to AI



Project Description
This project is an AI-based OCR (Optical Character Recognition) system that extracts text from receipt images and converts it into a structured, readable format.

The main purpose of this project is to automate the process of reading receipts manually and instead use image processing and OCR techniques to detect and extract text directly from images.

How the Project Works
Image Input The user provides a receipt image as input to the system.

Preprocessing The image is processed using OpenCV techniques such as:

Converting image to grayscale
Noise removal (if applied)
Thresholding to improve text visibility
This step improves the accuracy of OCR by enhancing the quality of the image.

Text Extraction (OCR) Tesseract OCR engine is used to extract text from the processed image. It scans the image and identifies characters and words.

Output Generation The extracted text is displayed as readable output on the screen. This text can be further used for data storage or analysis.

Features
Upload receipt image for processing
Automatic text extraction using OCR
Preprocessing to improve accuracy
Clean and readable text output
Technologies Used
Python
OpenCV (image preprocessing)
Tesseract OCR (text recognition)
Streamlit / Jupyter Notebook (for interface or execution)
Result
The system successfully converts receipt images into editable digital text, reducing manual effort and improving efficiency in data entry tasks.

## week8

---

# 📑 Receipt & Invoice AI Reader

This project is a smart tool that "reads" pictures of documents (like receipts and invoices). It can tell you what kind of document it is and automatically pull out important info like dates and business names.

---

## 🤔 What does it do?

1. **Reads Text**: Looks at an image and turns the picture of words into actual text you can copy.
2. **Identifies Documents**: Tells the difference between a Receipt, an Invoice, and a Contract.
3. **Finds Important Info**: Automatically finds dates, dollar amounts, and company names so you don't have to type them.
4. **Interactive Dashboard**: Provides a simple web page where you can upload a file and see the "smart" results instantly.

---

## 📂 What’s in this folder?

* `main.py`: The main program that runs the web tool.
* `classifier.pkl`: The "brain" that identifies document types.
* `vectorizer.pkl`: A helper file that helps the brain understand words.
* `requirements.txt`: A list of the "tools" Python needs to install to make this work.

---

## 🚀 How to run it

### 1. Install the "Reading" Engine

This project needs **Tesseract** installed on your computer to read text:

* **Windows**: [Download here](https://www.google.com/search?q=https://github.com/UB-Mannheim/tesseract/wiki)
* **Mac**: Open terminal and type `brew install tesseract`

### 2. Set up the Python Environment

Open your terminal in this folder and run these commands:

```bash
# Create a virtual environment (keeps things clean)
python -m venv venv

# Activate it
# On Windows: venv\Scripts\activate
# On Mac/Linux: source venv/bin/activate

# Install the necessary tools
pip install -r requirements.txt

# Download the English language pack
python -m spacy download en_core_web_sm

```

### 3. Start the Tool

Type this command to start the web server:

```bash
uvicorn main:app --reload

```

---

## 🧪 How to test it

1. Open your web browser to: `http://127.0.0.1:8000/docs`
2. Click on **POST /process**.
3. Click the **Try it out** button.
4. Upload a picture of a receipt from your computer.
5. Click **Execute** and watch the AI return the data!

---

## ✅ Deliverables Completed

* [x] AI Model trained with 90%+ accuracy.
* [x] Automatic extraction of dates and prices.
* [x] Web API created using FastAPI.
* [x] Code uploaded to GitHub.

