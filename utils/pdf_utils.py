import pdfplumber
import pytesseract
import cv2
import numpy as np
from pdf2image import convert_from_path

def ocr_pdf(pdf_path):
    images = convert_from_path(pdf_path, dpi=300)
    text = ""
    for img in images:
        arr = np.array(img)
        gray = cv2.cvtColor(arr, cv2.COLOR_BGR2GRAY)
        gray = cv2.threshold(gray, 140, 255, cv2.THRESH_BINARY)[1]
        text += pytesseract.image_to_string(gray)
    return text

def extract_pdf_text(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for pg in pdf.pages:
            text += (pg.extract_text() or "") + "\n"
    return text

def read_pdf(pdf_path):
    text = extract_pdf_text(pdf_path)
    return text if len(text) > 40 else ocr_pdf(pdf_path)
