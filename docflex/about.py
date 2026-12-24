"""Éditeur de DocFlex : identité de Xenovia Labs, affichée dans « À propos » et dans les installeurs.

Source : référentiel officiel de l'entreprise (site xenovialabs.com, src/config/company.ts).
"""

from __future__ import annotations

from datetime import date

COMPANY = {
    "brand": "Xenovia Labs",
    "legal_name": "XENOVIA LABS SARL",
    "legal_form": "société à responsabilité limitée unipersonnelle (SARLU) de droit ivoirien",
    "capital": "1 000 000 FCFA",
    "rccm": "CI-ABJ-03-2025-B13-08081",
    "address": "Cocody Angré, terminus 81/82, lot 29, îlot 01, Abidjan, Côte d’Ivoire",
    "city": "Cocody Angré, Abidjan, Côte d’Ivoire",
    "email": "contact@xenovialabs.com",
    "phone": "+225 07 20 01 28 52",
    "whatsapp": "2250720012852",
    "website": "https://xenovialabs.com",
    "tagline": "Des solutions numériques innovantes au service des entreprises et des entrepreneurs africains.",
}

PRODUCT_PAGE = "https://xenovialabs.com/produits/docflex"
SOURCE_CODE = "https://github.com/bielcitech/docflex"
LICENCE = "GNU AGPL-3.0"
FIRST_YEAR = 2026


def copyright_line() -> str:
    """« © 2026 XENOVIA LABS SARL » (ou « © 2026–2027 … » les années suivantes)."""
    year = date.today().year
    years = str(FIRST_YEAR) if year <= FIRST_YEAR else f"{FIRST_YEAR}–{year}"
    return f"© {years} {COMPANY['legal_name']}"


def legal_line() -> str:
    """« XENOVIA LABS SARL — SARLU au capital de 1 000 000 FCFA — RCCM CI-ABJ-… »"""
    return f"{COMPANY['legal_name']} — SARLU au capital de {COMPANY['capital']} — RCCM {COMPANY['rccm']}"


# Bibliothèques livrées avec l'application, et leur licence.
CREDITS = (
    ("PyMuPDF / MuPDF", "AGPL-3.0", "https://pymupdf.readthedocs.io"),
    ("Qt / PySide6", "LGPL-3.0", "https://www.qt.io/qt-for-python"),
    ("pdf2docx", "AGPL-3.0", "https://github.com/ArtifexSoftware/pdf2docx"),
    ("Tesseract OCR (données)", "Apache-2.0", "https://github.com/tesseract-ocr/tessdata_fast"),
    ("Pillow", "MIT-CMU", "https://python-pillow.org"),
    ("openpyxl", "MIT", "https://openpyxl.readthedocs.io"),
)
