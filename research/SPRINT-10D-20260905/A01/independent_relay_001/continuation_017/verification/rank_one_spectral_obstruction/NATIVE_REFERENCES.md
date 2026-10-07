# Source audit

The mandatory theorem-search calls returned no matches for the two explicit imports. Their complete queries and results are retained in audit_memory/reference_checks.jsonl. Web fallback located the exact published article. A PDF fetch through the web tool timed out; PowerShell downloaded the primary PDF successfully into this run.

- [Albicker and Griesmaier (2020), published article](https://publikationen.bibliothek.kit.edu/1000123682/87679145), DOI 10.1088/1361-6420/ab98a3. Section 2, Lemma 2.1 and Remark 2.2, printed pp. 3-4, give exterior solvability with connected exterior and permit an empty Neumann part. Equations (2.4)-(2.5) and the following paragraph define C3=1/(4pi) and the unitary operator I+2ik|C3|²F_article. Since F_article=4pi F_D, this is I+ikF_D/(2pi).
- [Annalena Albicker (2023), dissertation](https://publikationen.bibliothek.kit.edu/1000160690/151035122), DOI 10.5445/IR/1000160690. Supplementary corroboration in Section 2.2, printed p. 15 (PDF page 23): Lemma 2.9 states Rellich uniqueness and the discussion after (2.14) gives the analytic angular kernel.

Archived files: references/Albicker_Griesmaier_2020_published.pdf and its pdftotext extraction; references/Albicker_2023_dissertation.pdf and references/Albicker_2023_page_check.txt. All are covered by CHECKSUMS.sha256. Existing executable used: D:/texlive/2023/bin/windows/pdftotext.exe. No package or runtime installation occurred.

Extraction commands, relative to this result directory:

    & 'D:/texlive/2023/bin/windows/pdftotext.exe' -layout 'references/Albicker_Griesmaier_2020_published.pdf' 'references/Albicker_Griesmaier_2020_published.txt'
    & 'D:/texlive/2023/bin/windows/pdftotext.exe' -f 23 -l 23 -layout 'references/Albicker_2023_dissertation.pdf' 'references/Albicker_2023_page_check.txt'
