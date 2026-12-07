# PDF → Excel Contact Extractor

Turns a folder of PDFs (contact sheets, business cards, forms) into a clean, formatted Excel file — in seconds instead of hours of manual data entry.

## Features
- Reads every PDF in a folder (multi-page supported)
- Extracts labelled fields (Name, Company, Email, Phone, City)
- Finds emails and phone numbers even when they are not labelled
- Removes duplicates by email
- Excel output with styled header, auto column width, frozen header row and filters
- Keeps the source file name for each row, so results are easy to check

## Run
```bash
pip install pdfplumber openpyxl fpdf2
python make_samples.py              # creates demo PDFs in samples/
python extract.py samples contacts.xlsx
```
Scanned (image) PDFs can be supported by adding OCR (Tesseract).

## Tests
```bash
pytest -q
```
