from PyPDF2 import PdfReader
r = PdfReader(r'c:\Users\ladol\Downloads\cp312\Week 3\Analyzing-Recursive-Algorithms (1).pdf')
for i, p in enumerate(r.pages):
    print(f"--- PAGE {i+1} ---")
    print(p.extract_text())
