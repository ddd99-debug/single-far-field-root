# Actual tooling failures preserved

1. The downloaded primary PDF was successfully saved. Extraction with the installed interpreter and `import pymupdf` failed with `ModuleNotFoundError: No module named 'pymupdf'`.
2. The second extraction attempt using `from pypdf import PdfReader` failed with `ModuleNotFoundError: No module named 'pypdf'`. The immediately following rg reported that the text file did not exist.
3. The already installed `pdftotext -layout` command succeeded and produced sources/reference_ball_1804.05062.txt, whose relevant Section 3.1 was read.

No installation, replacement interpreter, bootstrap, upgrade, or settings change was attempted. These failures affect only the choice of existing PDF extraction tooling, not a mathematical claim.
