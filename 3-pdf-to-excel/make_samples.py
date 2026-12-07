"""Generate sample PDF business cards / contact sheets for the demo."""
from pathlib import Path

from fpdf import FPDF

CONTACTS = [
    [("Name", "John Carter"), ("Company", "Bluewave Ltd"), ("Email", "john.carter@bluewave.com"), ("Phone", "+1 (415) 555-0132"), ("City", "San Francisco")],
    [("Name", "Aisha Rahman"), ("Company", "Greenfield Foods"), ("Email", "aisha@greenfield.co.uk"), ("Phone", "+44 20 7946 0958"), ("City", "London")],
    [("Name", "Diego Morales"), ("Company", "Andes Logistics"), ("Email", "d.morales@andeslog.com"), ("Phone", "+56 2 2345 6789"), ("City", "Santiago")],
]


def main(out=Path(__file__).with_name("samples")):
    out.mkdir(exist_ok=True)
    for i in range(0, len(CONTACTS), 2):
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Helvetica", size=12)
        for contact in CONTACTS[i:i + 2]:
            for label, value in contact:
                pdf.cell(0, 8, f"{label}: {value}", new_x="LMARGIN", new_y="NEXT")
            pdf.cell(0, 8, "", new_x="LMARGIN", new_y="NEXT")
        pdf.output(str(out / f"contacts_{i // 2 + 1}.pdf"))


if __name__ == "__main__":
    main()
