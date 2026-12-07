from openpyxl import load_workbook

import make_samples
from extract import extract_folder, parse_text, write_excel


def test_parse_unlabelled_email_and_phone():
    rec = parse_text("Call Ana at +998 90 123 45 67 or ana@mail.uz")[0]
    assert rec["Email"] == "ana@mail.uz"
    assert rec["Phone"].startswith("+998")


def test_end_to_end(tmp_path):
    make_samples.main(tmp_path)
    rows = extract_folder(tmp_path)
    assert len(rows) == 3
    assert {r["Name"] for r in rows} == {"John Carter", "Aisha Rahman", "Diego Morales"}
    out = tmp_path / "out.xlsx"
    write_excel(rows, out)
    ws = load_workbook(out).active
    assert ws["A1"].value == "Name" and ws.max_row == 4
