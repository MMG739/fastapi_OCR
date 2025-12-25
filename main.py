from fastapi import FastAPI, UploadFile, File
import pytesseract
from PIL import Image
import io
import re
from datetime import datetime

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello on FastAPI OCR Service!"}

def extract_invoice_info(text: str) -> dict:
    """Extrait les informations clés d'une facture"""
    result = {
        "supplier_name": None,
        "total_amount": None,
        "invoice_date": None,
        "raw_text": text
    }
    
    # Extraire le montant total (cherche des patterns comme "Total: XXX€" ou "Total: XXX.XX")
    amount_patterns = [
        r'(?:total|Total|TOTAL)\s*:?\s*(\d+[.,]\d{2})\s*€?',
        r'(?:Montant|montant|MONTANT)\s*:?\s*(\d+[.,]\d{2})\s*€?',
        r'(?:Amount|Somme)\s*:?\s*(\d+[.,]\d{2})\s*€?'
    ]
    for pattern in amount_patterns:
        match = re.search(pattern, text)
        if match:
            result["total_amount"] = match.group(1).replace(',', '.')
            break
    
    # Extraire la date (formats français)
    date_patterns = [
        r'(\d{1,2}[/-]\d{1,2}[/-]\d{4})',  # DD/MM/YYYY ou DD-MM-YYYY
        r'(\d{1,2}\s+(?:janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre)\s+\d{4})',
    ]
    for pattern in date_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            result["invoice_date"] = match.group(1)
            break
    
    # Extraire le nom du fournisseur (première ligne ou avant la première occurrence de données)
    lines = text.split('\n')
    for line in lines[:5]:  # Cherche dans les 5 premières lignes
        line = line.strip()
        if line and len(line) > 3 and not any(keyword in line.lower() for keyword in ['facture', 'invoice', 'date', 'ref', 'numéro']):
            result["supplier_name"] = line
            break
    
    return result

@app.post("/ocr")
async def do_ocr(file: UploadFile = File(...)):
    # Lire l'image
    image_data = await file.read()
    image = Image.open(io.BytesIO(image_data))
    
    # Extraire le texte
    text = pytesseract.image_to_string(image, lang='fra')
    
    # Extraire les informations de facture
    invoice_info = extract_invoice_info(text)
    
    return {
        "filename": file.filename,
        "supplier_name": invoice_info["supplier_name"],
        "total_amount": invoice_info["total_amount"],
        "invoice_date": invoice_info["invoice_date"],
        "raw_text": text
    }