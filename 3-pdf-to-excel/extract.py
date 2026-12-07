"""Extract contact details from PDF files into a clean Excel spreadsheet.

Usage: python extract.py <folder_with_pdfs> [output.xlsx]
"""
import re
import sys
from pathlib import Path

import pdfplumber
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

FIELDS = ["Name", "Company", "Email", "Phone", "City"]
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE_RE = re.compile(r"\+?\d[\d\s().-]{7,}\d")


def parse_text(text):
    """Split text into contact blocks and pull out labelled fields; emails/phones also found unlabelled."""
    contacts = []
    for block in re.split(r"\n\s*\n|(?=\nName:)", text):
        rec = {}
        for line in block.splitlines():
            m = re.match(r"\s*(\w+)\s*:\s*(.+)", line)
            if m and m.group(1).capitalize() in FIELDS:
                rec[m.group(1).capitalize()] = m.group(2).strip()
        if "Email" not in rec and (m := EMAIL_RE.search(block)):
            rec["Email"] = m.group(0)
        if "Phone" not in rec and (m := PHONE_RE.search(block)):
            rec["Phone"] = m.group(0)
        if rec:
            contacts.append(rec)
    return contacts


def extract_folder(folder):
    rows = []
    for pdf_path in sorted(Path(folder).glob("*.pdf")):
        with pdfplumber.open(pdf_path) as pdf:
            text = "\n".join(page.extract_text() or "" for page in pdf.pages)
        for rec in parse_text(text):
            rec["Source"] = pdf_path.name
            rows.append(rec)
    # de-duplicate by email
    seen, unique = set(), []
    for r in rows:
        key = r.get("Email", "").lower() or id(r)
        if key not in seen:
            seen.add(key)
            unique.append(r)
    return unique


def write_excel(rows, out):
    wb = Workbook()
    ws = wb.active
    ws.title = "Contacts"
    headers = FIELDS + ["Source"]
    ws.append(headers)
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E78")
    for r in rows:
        ws.append([r.get(h, "") for h in headers])
    for i, h in enumerate(headers, 1):
        width = max(len(h), *(len(str(r.get(h, ""))) for r in rows)) if rows else len(h)
        ws.column_dimensions[get_column_letter(i)].width = width + 3
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    wb.save(out)


if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else "samples"
    out = sys.argv[2] if len(sys.argv) > 2 else "contacts.xlsx"
    rows = extract_folder(folder)
    write_excel(rows, out)
    print(f"Extracted {len(rows)} contacts -> {out}")
