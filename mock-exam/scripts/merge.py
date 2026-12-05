"""Merge the papers into the final PDFs and report page counts."""
from pathlib import Path
from pypdf import PdfReader, PdfWriter

DIST = Path(__file__).resolve().parent.parent / "dist"
OUT = {
    "Multilevel_Mock_Exam.pdf": ["1_listening", "2_reading", "3_writing", "4_answer_sheet", "5_writing_sheet"],
    "Answer_Sheets.pdf": ["4_answer_sheet", "5_writing_sheet"],
    "Answer_Key.pdf": ["answer_key"],
}
EXPECT = {"1_listening": 6, "2_reading": 9, "3_writing": 3, "4_answer_sheet": 1, "5_writing_sheet": 3, "answer_key": 1}
for part, n in EXPECT.items():
    got = len(PdfReader(DIST / f"{part}.pdf").pages)
    print(f"{part}: {got} pages" + ("" if got == n else f"  <-- expected {n}"))
for out, parts in OUT.items():
    w = PdfWriter()
    for p in parts:
        w.append(str(DIST / f"{p}.pdf"))
    w.write(DIST / out)
    print("wrote", out, len(w.pages), "pages")
