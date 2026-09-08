# Fresh primary-source access

The arXiv theorem searches were performed first. None returned an exact match
for the cited complete formulas or Kirsch theorem. The native web tool then
accessed DLMF 10.53, 10.49, 10.50, 10.51 and 14.7 and Kirsch's complete paper.
Detailed formula and hypothesis comparisons are in the run's reference_checks.

The first standard-library retrieval using source_check.py returned HTTP 403
for the people.math.ethz.ch PDF URL. That script is retained unchanged.
The web screenshot attempts failed with a cache miss; they were not counted
as visual evidence. The web tool also rejected application/x-tex resources;
the full HTML formulas were successfully read instead.

The alternate cited URL succeeded with installed PowerShell:

```powershell
Invoke-WebRequest -Uri 'https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf' -OutFile 'results/20260908T220432Z_588a8c1209c3/primary_sources/KIR93.pdf' -UserAgent 'Mozilla/5.0'
```

The resulting PDF has 17 pages and 596291 bytes. SHA-256:
`626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34`.
Installed Poppler rendered printed pages 83, 86 and 87; all three were visually
inspected. Installed pdftotext extracted printed pages 82-87 for reading.
No PDF Python package or other software was installed.

Theorem 2.1's assumptions and negative boundary sign match the packet.
The Herglotz/incident variation and smooth far-field topology are separately
justified deductions in the supplied proof, as recorded in reference_checks.
