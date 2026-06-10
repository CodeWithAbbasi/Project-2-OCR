from fastapi import FastAPI, File, UploadFile
import uvicorn
import joblib
import pytesseract
from PIL import Image
import io
import spacy
import re

app = FastAPI(title="Document Intelligence API")

# 1. Load the models you trained on Kaggle
classifier = joblib.load("classifier.pkl")
vectorizer = joblib.load("vectorizer.pkl")
nlp = spacy.load("en_core_web_sm")

# Helper functions from Lab 7
def get_text_from_image(file_bytes):
    img = Image.open(io.BytesIO(file_bytes))
    return pytesseract.image_to_string(img)

@app.get("/")
def home():
    return {"message": "Document API is running!"}

# Task 2.1: Classification Endpoint
@app.post("/classify")
async def classify_document(file: UploadFile = File(...)):
    contents = await file.read()
    text = get_text_from_image(contents)
    
    # Transform and Predict
    text_vec = vectorizer.transform([text])
    prediction = classifier.predict(text_vec)[0]
    
    return {"filename": file.filename, "document_type": prediction}

# Task 2.2: Information Extraction Endpoint
@app.post("/extract")
async def extract_info(file: UploadFile = File(...)):
    contents = await file.read()
    text = get_text_from_image(contents)
    
    # Use your Regex/NER logic from Lab 7
    doc = nlp(text)
    entities = {ent.label_: ent.text for ent in doc.ents}
    
    return {"extracted_entities": entities}

# Task 2.3: Combined Process Endpoint
@app.post("/process")
async def process_document(file: UploadFile = File(...)):
    contents = await file.read()
    text = get_text_from_image(contents)
    
    # Classify
    text_vec = vectorizer.transform([text])
    doc_type = classifier.predict(text_vec)[0]
    
    # Extract (Simulated simple extraction)
    return {
        "document_type": doc_type,
        "raw_text_snippet": text[:100],
        "status": "Success"
    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
    