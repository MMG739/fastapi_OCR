# FastAPI OCR Service

Service d'extraction de texte et d'analyse de factures utilisant FastAPI et Tesseract OCR.

## Fonctionnalités

- **OCR (Optical Character Recognition)** : Extraction de texte à partir d'images
- **Analyse de factures** : Extraction automatique des informations clés :
  - Nom du fournisseur
  - Montant total
  - Date de facture
  - Texte brut complet

## Prérequis

- Python 3.8+
- Tesseract OCR installé sur votre système
  - **Windows** : Télécharger depuis [GitHub](https://github.com/UB-Mannheim/tesseract/wiki)
  - **Linux** : `sudo apt-get install tesseract-ocr tesseract-ocr-fra`
  - **macOS** : `brew install tesseract tesseract-lang`

## Installation

1. Cloner le dépôt :
```bash
git clone <url-du-repo>
cd fastapi_OCR
```

2. Installer les dépendances :
```bash
pip install -r requirements.txt
```

## Utilisation

### Lancer le serveur

```bash
uvicorn main:app --reload
```

Le serveur sera accessible à l'adresse : `http://127.0.0.1:8000`

### Documentation API

Une fois le serveur lancé, accédez à la documentation interactive :
- Swagger UI : `http://127.0.0.1:8000/docs`
- ReDoc : `http://127.0.0.1:8000/redoc`

### Endpoints disponibles

#### GET /
Point d'entrée principal pour vérifier que le service est actif.

**Réponse :**
```json
{
  "message": "Hello on FastAPI OCR Service!"
}
```

#### POST /ocr
Analyse une image et extrait les informations de facture.

**Paramètres :**
- `file` : Fichier image (JPG, PNG, etc.)

**Réponse :**
```json
{
  "filename": "facture.jpg",
  "supplier_name": "Nom du fournisseur",
  "total_amount": "123.45",
  "invoice_date": "25/12/2025",
  "raw_text": "Texte complet extrait..."
}
```

### Exemple avec cURL

```bash
curl -X POST "http://127.0.0.1:8000/ocr" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@chemin/vers/facture.jpg"
```

### Exemple avec Python

```python
import requests

url = "http://127.0.0.1:8000/ocr"
files = {"file": open("facture.jpg", "rb")}
response = requests.post(url, files=files)
print(response.json())
```

## Structure du projet

```
fastapi_OCR/
├── main.py              # Application FastAPI principale
├── requirements.txt     # Dépendances Python
├── README.md           # Documentation
├── .gitignore          # Fichiers à ignorer par Git
└── images/             # Dossier pour les images de test
```

## Langues supportées

Par défaut, le service utilise le français (`fra`) pour l'OCR. Pour ajouter d'autres langues, modifiez le paramètre `lang` dans la fonction `pytesseract.image_to_string()`.

## Développement

Pour contribuer au projet :

1. Créer une branche : `git checkout -b feature/nouvelle-fonctionnalite`
2. Commiter les changements : `git commit -am 'Ajout nouvelle fonctionnalité'`
3. Pousser la branche : `git push origin feature/nouvelle-fonctionnalite`
4. Créer une Pull Request

## Licence

Ce projet est sous licence MIT.
