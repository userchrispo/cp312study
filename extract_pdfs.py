import fitz, os, glob

base = r'c:\Users\ladol\Downloads\cp312'
output_file = os.path.join(base, 'all_content.txt')

with open(output_file, 'w', encoding='utf-8') as out:
    for week in range(1, 7):
        folder = os.path.join(base, f'Week {week}')
        pdfs = sorted(glob.glob(os.path.join(folder, '*.pdf')))
        for pdf_path in pdfs:
            doc = fitz.open(pdf_path)
            name = os.path.basename(pdf_path)
            out.write(f'\n{"="*60}\n')
            out.write(f'WEEK {week}: {name}\n')
            out.write(f'{"="*60}\n\n')
            for page in doc:
                out.write(page.get_text())
            doc.close()

print("Done! Written to all_content.txt")
