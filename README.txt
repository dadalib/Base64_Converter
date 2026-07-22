PDF → Base64
python base64_converter.py encode document.pdf document.b64

CSV → Base64
python base64_converter.py encode data.csv data.b64

Base64 → PDF
python base64_converter.py decode document.b64 document.pdf
``
Base64 → CSV
python base64_converter.py decode data.b64 data.csv

✅ Why this approach (IT-friendly)

✔ No third‑party libraries
✔ Works on Windows / Linux / macOS
✔ Safe for large files
✔ Easy to integrate in scripts, automation or ticket tooling
✔ Clear error handling

If you want, I can also:

Add drag‑and‑drop support (Windows)
Convert multiple files at once
Wrap this into a PowerShell or batch script
Provide a GUI version

================
Pip Dependencies
================

pyinstaller==6.21.0

==================
ico
==================
🚀 Option A — Fastest (online converter)
Take any PNG (e.g. a simple icon like 🔐 or 📄)
Upload to: 👉 https://convertico.com/
Download the .ico

===================
Build 
===================

pyinstaller --onefile --clean --name Base64_Converter --icon=compact_pdf_binary_sync.ico --version-file=version.txt base64_converter.py