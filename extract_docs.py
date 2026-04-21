#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys

try:
    from docx import Document
    from PyPDF2 import PdfReader
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "python-docx", "PyPDF2", "-q"])
    from docx import Document
    from PyPDF2 import PdfReader

docx_path = r'c:\Users\bhand\Downloads\carrerguide\Agentic AI Project Guidance  (1).docx'
pdf_path = r'c:\Users\bhand\Downloads\carrerguide\Capstone_Project_Guidelines - V2.pdf'

# Extract DOCX
print("=" * 80)
print("AGENTIC AI PROJECT GUIDANCE (from DOCX)")
print("=" * 80)
try:
    doc = Document(docx_path)
    for para in doc.paragraphs:
        if para.text.strip():
            print(para.text)
    
    for table in doc.tables:
        print("\n[TABLE]")
        for row in table.rows:
            row_text = " | ".join([cell.text.strip() for cell in row.cells])
            print(row_text)
except Exception as e:
    print(f"Error reading DOCX: {e}")

print("\n\n")
print("=" * 80)
print("CAPSTONE PROJECT GUIDELINES (from PDF)")
print("=" * 80)

# Extract PDF
try:
    reader = PdfReader(pdf_path)
    for page_num, page in enumerate(reader.pages):
        print(f"\n--- PAGE {page_num + 1} ---")
        text = page.extract_text()
        if text.strip():
            print(text)
except Exception as e:
    print(f"Error reading PDF: {e}")
